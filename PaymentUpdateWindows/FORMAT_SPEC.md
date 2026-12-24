# To'lov ma'lumotlarini yangilash — dastlabki format

## Excel manba fayli

Windows administrator dasturi quyidagi ustunlarni qabul qiladi:

| Ustun | Turi | Izoh |
|---|---|---|
| `hemis_id` | matn | HEMISdagi o'zgarmas talaba IDsi; bo'sh va takroriy bo'lmasligi kerak |
| `full_name` | matn | Talaba F.I.Sh.; tekshirish uchun |
| `contract_total` | son | Jami kontrakt summasi, so'mda |
| `contract_debt` | son | Kontrakt qarzdorligi, so'mda |
| `dorm_total` | son | Yotoqxona bo'yicha jami hisoblangan summa, so'mda |
| `dorm_debt` | son | Yotoqxona qarzdorligi, so'mda |

Excelda HEMIS ID ustuni matn sifatida saqlanishi kerak. Summalar manfiy bo'lmasligi kerak. Kontrakt qarzdorligi jami kontrakt summasidan oshmasligi kerak.

## Qoidalar

- Ichki Android `id` qiymati o'zgarmaydi; tashqi moslashtirish `hemis_id` orqali amalga oshadi.
- Delta paket: avvalgi qabul qilingan ma'lumotlar bilan solishtirganda o'zgargan yozuvlar va maydonlargina yuboriladi.
- Full paket: fayldagi barcha talabalar bo'yicha to'lov ma'lumotlarini yangilaydi.
- Paket kelmagani uchun Android ilovadagi talaba avtomatik o'chirilmaydi.
- Yangilanish paketi Android ilovadagi telefon, manzil, foto, izoh kabi murabbiy ma'lumotlarini o'zgartirmaydi.
- Kontrakt jami summa va qarzdorlik qiymatlari yangi fayldagi qiymatlar bilan almashtiriladi.
- Yotoqxona ma'lumoti berilmagan yoki yotoqxona ustunlari bo'sh bo'lgan yozuvda yotoqxona jami summa va qarzdorlik 0 deb olinadi. Shu sababli Excel manba faylida yotoqxona ustunlari bo'lishi lozim.
- Delta taqqoslashida yangi fayldagi yotoqxona qiymati 0 bo'lsa, avvalgi qarzdorlik ham 0 ga yangilanadi.
- Faylda bo'lmagan talaba Android bazasidan o'chirilmaydi.
- Noma'lum HEMIS IDlar administratorga alohida ko'rsatiladi; tasdiqsiz yangi talaba sifatida qo'shilmaydi.
- Har bir paketda fakultet identifikatori, yagona paket IDsi, turi (`delta` yoki `full`), yaratilgan vaqt, paket versiyasi, yozuvlar va elektron raqamli imzo bo'ladi.
- Android ilova imzo va fakultetni tekshiradi, takroriy paketni rad etadi, avval zaxira yaratadi va o'zgarishlarni tasdiqlashdan keyingina qo'llaydi.

## Delta uchun taqqoslash

Windows dasturi oldingi muvaffaqiyatli eksport/snapshotni saqlaydi. Yangi Excel yuklanganda HEMIS ID bo'yicha taqqoslaydi. Faqat farq topilgan maydonlar paketga kiritiladi. Administrator o'zgarishlar ro'yxatini ko'rib, tasdiqlaydi. Snapshot faqat paket muvaffaqiyatli yaratilgandan keyin yangilanadi.

## Muhim cheklov

Bu hujjat dastlabki texnik kelishuvdir. Fakultet identifikatori, imzo kalitini saqlash va HEMIS Excel ustunining amaldagi nomi ishlab chiqishdan oldin alohida tasdiqlanadi.
