# Guruh murabbiyi — to‘lov yangilanish paketi formati

## 1. Excel manba ustunlari

Windows administrator dasturi quyidagi ustunlardan foydalanadi. HEMIS ID matn ko‘rinishida o‘qiladi va boshidagi nollar saqlanadi.

| Excel ustuni | Talab | Izoh |
|---|---|---|
| `HEMIS_ID` | Majburiy | HEMISdagi o‘zgarmas talaba IDsi |
| `FISH` | Majburiy | F.I.Sh.; tekshirish uchun |
| `FAKULTET` | Ixtiyoriy | Fakultet nomi |
| `KURS` | Ixtiyoriy | Kurs |
| `GURUH` | Ixtiyoriy | Guruh nomi; Androiddagi guruh bilan mosligi alohida tekshiriladi |
| `TALIM_SHAKLI` | Ixtiyoriy | Ta’lim shakli |
| `TURAR_JOY_TURI` | Ixtiyoriy | Turar joy turi |
| `MOLIYALASHTIRISH_TURI` | Full uchun tavsiya etiladi | `Grant` yoki `Kontrakt` |
| `KONTRAKT_JAMI` | Kontrakt uchun | Jami kontrakt summasi, so‘mda |
| `KONTRAKT_QARZ` | Kontrakt uchun | Kontrakt qarzdorligi, so‘mda |
| `JINS` | Ixtiyoriy | `Erkak` yoki `Ayol` |
| `IJTIMOIY_TOIFA` | Ixtiyoriy | Universitet tasdiqlagan rasmiy toifa nomi |
| `TTJ_QARZ_OYLIK` | Ixtiyoriy | Yotoqxona bo‘yicha oylik qarzdorlikning bitta summasi |

Manfiy qarzdorlik 0 deb olinadi. Kontrakt qarzdorligi kontrakt summasidan oshmasligi kerak. Grant talaba uchun kontrakt jami va qarzi 0 bo‘ladi.

## 2. Androidga uzatiladigan JSON

Paketning yuqori darajadagi maydonlari:

- `schemaVersion`: hozircha 1
- `facultyId`: `termiz-kimyo`
- `packageId`: har bir paket uchun yagona identifikator
- `packageType`: `delta` yoki `full`
- `createdAt`: ISO 8601 sana-vaqt
- `records`: yozuvlar massivi

Har bir yozuv `hemisId` va `fields` obyektidan iborat. `fields` ichidagi ruxsat etilgan kalitlar:

- `contractTotal`
- `contractDebt`
- `dormDebt`
- `study` (`Grant` yoki `Kontrakt`)
- `gender` (`Erkak` yoki `Ayol`)
- `socialCategory`

Misol:

```json
{
  "schemaVersion": 1,
  "facultyId": "termiz-kimyo",
  "packageId": "unique-package-id",
  "packageType": "delta",
  "createdAt": "2026-12-25T10:00:00+05:00",
  "records": [
    {
      "hemisId": "0012345",
      "fields": {
        "contractTotal": 12000000,
        "contractDebt": 2500000,
        "dormDebt": 300000,
        "study": "Kontrakt",
        "gender": "Ayol",
        "socialCategory": "Universitet tasdiqlagan toifa"
      }
    }
  ]
}
```

## 3. Yangilash qoidalari

- Android ichki talaba `id` qiymati o‘zgarmaydi; moslashtirish faqat `hemisId` orqali bajariladi.
- Delta paketda faqat yuborilgan maydonlar yangilanadi. Paketda yo‘q maydon avvalgi qiymatini saqlaydi.
- Full paketda `dormDebt` maydoni berilmagan bo‘lsa, yotoqxona qarzi 0 deb olinadi.
- Full paketda `study` qiymati bo‘lishi kerak. `Grant` bo‘lsa kontrakt jami va qarzi 0 ga tushiriladi.
- `contractTotal`, `contractDebt`, `dormDebt` manfiy bo‘lishi mumkin emas.
- Faylda yoki paketda yo‘q talaba Android bazasidan o‘chirilmaydi.
- Noma’lum HEMIS IDlar avtomatik yangi talaba sifatida qo‘shilmaydi; administratorga ko‘rsatiladi.
- Talabaning F.I.Sh., foto, telefon, manzil, oilaviy holat, izoh, qoidabuzarlik va yutuq qaydlari yangilanish paketi orqali o‘zgartirilmaydi.
- Takroriy `packageId` qayta qo‘llanishi rad etiladi.
- Paket avval ko‘rib chiqiladi; murabbiy tasdiqlagandan keyingina qo‘llanadi.

## 4. Xavfsizlik holati

Androiddagi hozirgi sinov import oynasi fakultet identifikatori, paket tuzilishi va takroriy paketni tekshiradi. Raqamli imzo tekshiruvi hali ulanmagan. Shu sababli bu bosqich faqat ishonchli manbadan olingan sinov paketlari uchun mo‘ljallangan. Ishchi versiyaga chiqarishdan oldin Windows dasturida xususiy kalit bilan imzolash va Androidda ochiq kalit bilan tekshirish majburiy.

## 5. Delta taqqoslash

Windows dasturi oldingi eksport snapshotini saqlaydi va yangi Excelni HEMIS ID bo‘yicha solishtiradi. Faqat o‘zgargan maydonlar delta paketga yoziladi. Snapshot paket muvaffaqiyatli yaratilgandan keyin yangilanadi.
