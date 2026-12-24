# Guruh murabbiyi — Windows administrator dasturi

## Ishga tushirish (Python bilan)
1. Python 3.11 yoki yangiroq o‘rnating.
2. Papkada terminal oching.
3. `pip install -r requirements.txt`
4. `python app.py`

## EXE yaratish
Windows kompyuterida shu papkada:
```powershell
pip install -r requirements.txt
pyinstaller --noconfirm --onefile --windowed --name GuruhMurabbiyiAdmin app.py
```
Tayyor fayl `dist/GuruhMurabbiyiAdmin.exe` ichida bo‘ladi. Birinchi marta Excel (.xlsx) o‘qish uchun openpyxl exe ichiga kiritiladi.

## Ish tartibi
- Excel yoki CSV tanlang.
- Delta yoki Full turini belgilang.
- Jadvaldagi yozuvlarni ko‘rib chiqing.
- JSON paket yarating.
- Paketni Telegram orqali murabbiylarga yuboring.

Delta snapshot `snapshot.json` faylida saqlanadi. Uni o‘chirish delta taqqoslash tarixini yangidan boshlaydi. Full paket ham snapshotni yangilaydi.

## Hozirgi cheklov
Bu ishlab chiqish prototipi. JSON paketda hozircha raqamli imzo yo‘q. Android ilovadagi tekshiruv ham imzo tekshirmaydi. Rasmiy foydalanishdan oldin Ed25519 raqamli imzo, kalitni xavfsiz saqlash va Androidda ochiq kalit orqali tekshirish qo‘shilishi shart.
