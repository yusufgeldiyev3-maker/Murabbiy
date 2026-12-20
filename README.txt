GURUH MURABBIYI — ANDROID STUDIO LOYIHASI

Ushbu loyiha HTML prototipni Android WebView ichida offline ochadi.
Talaba rasmi kiritish uchun Android fayl tanlash oynasi WebView bilan bog'langan.
Ma'lumotlar WebView localStorage xotirasida saqlanadi.

APK yig'ish:
1. Android Studio orqali ushbu papkani Open qiling.
2. Gradle sync tugashini kuting (Android Gradle Plugin va SDK yuklanishi mumkin).
3. Build > Build Bundle(s) / APK(s) > Build APK(s) ni tanlang.
4. APK app/build/outputs/apk/debug/app-debug.apk ichida hosil bo'ladi.

Eslatma:
- Ushbu muhitda Android SDK va Gradle mavjud bo'lmagani sabab APK binar fayli bu yerda kompilyatsiya qilinmadi.
- Ushbu boshlang'ich WebView o'rami offline ishlaydi; keyingi bosqichda PIN-kodning haqiqiy himoyasi, shifrlangan baza va Android-native backup/restore oqimini yakuniy sinovdan o'tkazish kerak.
