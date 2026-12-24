import csv
import json
import os
import sys
import uuid
import hashlib
from datetime import datetime, timezone
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

try:
    from openpyxl import load_workbook
except ImportError:
    load_workbook = None

FACULTY_ID = "termiz-kimyo"
SCHEMA_VERSION = 1
FIELDS = ("contractTotal", "contractDebt", "dormDebt", "study", "gender", "socialCategory")
REQUIRED = ("HEMIS_ID", "FISH")
APP_NAME = "Guruh murabbiyi — administrator"

def app_dir():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent

def norm_header(value):
    return str(value or "").strip().upper().replace(" ", "_")

def clean_text(value):
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()

def number(value, label, allow_blank=True):
    if value is None or clean_text(value) == "":
        if allow_blank:
            return None
        raise ValueError(f"{label}: qiymat kiritilmagan")
    try:
        n = round(float(str(value).replace(" ", "").replace(",", ".")))
    except Exception:
        raise ValueError(f"{label}: son ko‘rinishida emas ({value})")
    if n < 0:
        n = 0
    return int(n)

def read_source(path):
    ext = Path(path).suffix.lower()
    if ext == ".csv":
        with open(path, "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        if not rows:
            raise ValueError("CSV fayl bo‘sh.")
        headers = [norm_header(x) for x in rows[0]]
        return [dict(zip(headers, row)) for row in rows[1:] if any(clean_text(x) for x in row)]
    if ext in (".xlsx", ".xlsm"):
        if load_workbook is None:
            raise ValueError("Excel faylini o‘qish uchun openpyxl kerak.")
        wb = load_workbook(path, read_only=True, data_only=True)
        ws = wb.active
        iterator = ws.iter_rows(values_only=True)
        headers = [norm_header(x) for x in next(iterator, [])]
        result = []
        for row in iterator:
            if not any(x is not None and clean_text(x) for x in row):
                continue
            result.append({headers[i]: row[i] for i in range(min(len(headers), len(row))) if headers[i]})
        wb.close()
        return result
    raise ValueError("Faqat .xlsx yoki .csv fayl tanlang.")

def row_to_record(row, package_type):
    hid = clean_text(row.get("HEMIS_ID"))
    name = clean_text(row.get("FISH"))
    if not hid:
        raise ValueError("HEMIS_ID bo‘sh.")
    if not name:
        raise ValueError(f"{hid}: FISH bo‘sh.")
    study_raw = clean_text(row.get("MOLIYALASHTIRISH_TURI")).lower()
    if study_raw in ("grant", "davlat granti"):
        study = "Grant"
    elif study_raw in ("kontrakt", "to‘lov-kontrakt", "tolov-kontrakt"):
        study = "Kontrakt"
    elif package_type == "full":
        raise ValueError(f"{hid} — {name}: MOLIYALASHTIRISH_TURI Grant yoki Kontrakt bo‘lishi kerak.")
    else:
        study = None

    fields = {}
    if study:
        fields["study"] = study
    if study == "Grant":
        fields["contractTotal"] = 0
        fields["contractDebt"] = 0
    else:
        total = number(row.get("KONTRAKT_JAMI"), "KONTRAKT_JAMI")
        debt = number(row.get("KONTRAKT_QARZ"), "KONTRAKT_QARZ")
        if package_type == "full" and (total is None or debt is None):
            raise ValueError(f"{hid} — {name}: kontrakt talabasi uchun KONTRAKT_JAMI va KONTRAKT_QARZ to‘ldirilishi kerak.")
        if total is not None:
            fields["contractTotal"] = total
        if debt is not None:
            if total is not None and debt > total:
                raise ValueError(f"{hid} — {name}: kontrakt qarzi jami summadan katta.")
            fields["contractDebt"] = debt
    dorm = number(row.get("TTJ_QARZ_OYLIK"), "TTJ_QARZ_OYLIK")
    if dorm is not None:
        fields["dormDebt"] = dorm
    elif package_type == "full":
        fields["dormDebt"] = 0

    gender_raw = clean_text(row.get("JINS")).lower()
    if gender_raw:
        if gender_raw in ("erkak", "o‘g‘il", "ogil", "male", "m"):
            fields["gender"] = "Erkak"
        elif gender_raw in ("ayol", "qiz", "female", "f"):
            fields["gender"] = "Ayol"
        else:
            raise ValueError(f"{hid}: JINS qiymati Erkak yoki Ayol bo‘lishi kerak.")
    social = clean_text(row.get("IJTIMOIY_TOIFA"))
    if social:
        fields["socialCategory"] = social
    return {"hemisId": hid, "name": name, "group": clean_text(row.get("GURUH")), "fields": fields}

class AdminApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("1020x700")
        self.root.minsize(820, 560)
        self.source_path = None
        self.records = []
        self.package = None
        self.snapshot_path = app_dir() / "snapshot.json"
        self.snapshot = self.load_snapshot()
        self.make_ui()

    def load_snapshot(self):
        try:
            return json.loads(self.snapshot_path.read_text(encoding="utf-8"))
        except Exception:
            return {}

    def make_ui(self):
        style = ttk.Style()
        try:
            style.theme_use("vista")
        except Exception:
            pass
        outer = ttk.Frame(self.root, padding=18)
        outer.pack(fill="both", expand=True)
        ttk.Label(outer, text="Guruh murabbiyi", font=("Segoe UI", 21, "bold")).pack(anchor="w")
        ttk.Label(outer, text="Excel ma’lumotlarini tekshirish va Android uchun yangilanish paketi tayyorlash", foreground="#58677d").pack(anchor="w", pady=(2, 14))
        top = ttk.Frame(outer)
        top.pack(fill="x", pady=(0, 12))
        ttk.Button(top, text="Excel / CSV tanlash", command=self.choose_file).pack(side="left")
        self.file_label = ttk.Label(top, text="Fayl tanlanmagan")
        self.file_label.pack(side="left", padx=12)
        ttk.Label(top, text="Paket turi:").pack(side="left", padx=(20, 5))
        self.kind = tk.StringVar(value="delta")
        ttk.Radiobutton(top, text="O‘zgarishlar (Delta)", variable=self.kind, value="delta", command=self.refresh_preview).pack(side="left")
        ttk.Radiobutton(top, text="To‘liq (Full)", variable=self.kind, value="full", command=self.refresh_preview).pack(side="left", padx=8)
        summary = ttk.LabelFrame(outer, text="Tekshiruv natijasi", padding=10)
        summary.pack(fill="x", pady=(0, 12))
        self.summary = ttk.Label(summary, text="Excel faylni tanlang.")
        self.summary.pack(anchor="w")
        cols = ("hemis", "name", "group", "study", "contract", "debt", "dorm", "change")
        self.tree = ttk.Treeview(outer, columns=cols, show="headings", height=18)
        headings = {"hemis":"HEMIS ID","name":"F.I.SH.","group":"Guruh","study":"Moliyalashtirish","contract":"Kontrakt jami","debt":"Kontrakt qarzi","dorm":"TTJ oylik qarzi","change":"Holat"}
        widths = {"hemis":105,"name":220,"group":100,"study":115,"contract":110,"debt":110,"dorm":110,"change":120}
        for col in cols:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="w")
        self.tree.pack(fill="both", expand=True)
        bottom = ttk.Frame(outer)
        bottom.pack(fill="x", pady=(14, 0))
        ttk.Button(bottom, text="Tekshirish", command=self.refresh_preview).pack(side="left")
        ttk.Button(bottom, text="JSON paket yaratish", command=self.export_package).pack(side="right")
        ttk.Label(outer, text="Eslatma: bu sinov versiyasida raqamli imzo hali qo‘shilmagan. Ishchi foydalanishdan oldin imzo tekshiruvi ulanadi.", foreground="#a05a00", wraplength=950).pack(anchor="w", pady=(12, 0))

    def choose_file(self):
        path = filedialog.askopenfilename(filetypes=[("Excel va CSV", "*.xlsx *.xlsm *.csv")])
        if not path:
            return
        try:
            rows = read_source(path)
            missing = [x for x in REQUIRED if not rows or x not in rows[0]]
            if missing:
                raise ValueError("Majburiy ustunlar topilmadi: " + ", ".join(missing))
            parsed, ids = [], set()
            for i, row in enumerate(rows, start=2):
                rec = row_to_record(row, self.kind.get())
                if rec["hemisId"] in ids:
                    raise ValueError(f"{i}-qator: takroriy HEMIS_ID {rec['hemisId']}")
                ids.add(rec["hemisId"])
                parsed.append(rec)
            if not parsed:
                raise ValueError("Faylda talabalar yozuvi topilmadi.")
            self.source_path, self.records = path, parsed
            self.file_label.config(text=Path(path).name)
            self.refresh_preview()
        except Exception as exc:
            messagebox.showerror("Faylni tekshirish", str(exc))

    def make_payload_fields(self, rec):
        f = dict(rec["fields"])
        if self.kind.get() == "full" and "dormDebt" not in f:
            f["dormDebt"] = 0
        return f

    def refresh_preview(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        if not self.records:
            self.summary.config(text="Excel faylni tanlang.")
            return
        kind = self.kind.get()
        changes = 0
        for rec in self.records:
            f = self.make_payload_fields(rec)
            old = self.snapshot.get(rec["hemisId"], {})
            changed = {k:v for k,v in f.items() if old.get(k) != v}
            if kind == "full" or changed:
                changes += 1
                status = "To‘liq yozuv" if kind == "full" else "O‘zgargan"
            else:
                status = "O‘zgarish yo‘q"
            self.tree.insert("", "end", values=(rec["hemisId"],rec["name"],rec["group"],f.get("study","—"),f.get("contractTotal","—"),f.get("contractDebt","—"),f.get("dormDebt","—"),status))
        self.summary.config(text=f"Fayldagi talabalar: {len(self.records)} | Paketga kiradigan yozuvlar: {changes} | Takroriy HEMIS ID: 0")

    def export_package(self):
        if not self.records:
            messagebox.showwarning("Ma’lumot yo‘q", "Avval Excel yoki CSV faylni tanlang.")
            return
        kind = self.kind.get()
        out_records, new_snapshot = [], dict(self.snapshot)
        for rec in self.records:
            fields = self.make_payload_fields(rec)
            old = self.snapshot.get(rec["hemisId"], {})
            if kind == "delta":
                fields = {k:v for k,v in fields.items() if old.get(k) != v}
                if not fields:
                    continue
            out_records.append({"hemisId":rec["hemisId"],"fields":fields})
            current_fields = dict(self.make_payload_fields(rec))
            if kind == "delta":
                merged = dict(new_snapshot.get(rec["hemisId"], {}))
                merged.update(current_fields)
                new_snapshot[rec["hemisId"]] = merged
            else:
                new_snapshot[rec["hemisId"]] = current_fields
        if not out_records:
            messagebox.showinfo("O‘zgarish yo‘q", "Snapshot bilan solishtirganda yangi o‘zgarish topilmadi.")
            return
        now = datetime.now().astimezone().isoformat(timespec="seconds")
        payload = {"schemaVersion":SCHEMA_VERSION,"facultyId":FACULTY_ID,"packageId":str(uuid.uuid4()),"packageType":kind,"createdAt":now,"records":out_records}
        suggested = f"guruh-murabbiyi-{kind}-{datetime.now().strftime('%Y%m%d-%H%M')}.json"
        path = filedialog.asksaveasfilename(defaultextension=".json",initialfile=suggested,filetypes=[("JSON paket","*.json")])
        if not path:
            return
        try:
            data = json.dumps(payload,ensure_ascii=False,indent=2)
            Path(path).write_text(data,encoding="utf-8")
            # Snapshot is committed only after successful package write.
            self.snapshot_path.write_text(json.dumps(new_snapshot,ensure_ascii=False,indent=2),encoding="utf-8")
            self.snapshot = new_snapshot
            messagebox.showinfo("Tayyor",f"Paket yaratildi.\nYozuvlar: {len(out_records)}\nFayl: {path}\n\nPaketni Telegram orqali murabbiylarga yuborishingiz mumkin.")
            self.refresh_preview()
        except Exception as exc:
            messagebox.showerror("Eksport xatosi",str(exc))

if __name__ == "__main__":
    root = tk.Tk()
    AdminApp(root)
    root.mainloop()
