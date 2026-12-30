# البناء الأصلي — ورّاق

لا يوجد مشروع Xcode/Android ملتزم؛ القوالب في `native/ci/` تولّد مشاريع Capacitor 8 في GitHub Actions من أصول الويب نفسها، بمعرف الحزمة com.turkik69.warraq.

## iOS
قالب `native/ci/native-ios.yml` على مشغّل macOS: ينسخ أصول الويب إلى www، يثبّت Capacitor، يضيف منصة iOS، يضبط أوصاف الأذونات العربية (صور/كاميرا/موقع)، ثم يبني للمحاكي دون توقيع ويرفع الناتج. البناء الموقّع للنشر يحتاج حساب Apple Developer وشهادة توزيع وملف توفير App Store في GitHub Secrets.

## Android (Google Play)
قالب `native/ci/native-android.yml` على Ubuntu: Capacitor 8 + JDK 21، يثبّت compile/target SDK 36، أذونات إنترنت وموقع عند الطلب فقط (صور الكتب بمنتقي النظام)، يبني AAB إصدار غير موقّع للتحقق ويفحص محاذاة 16KB لأي مكتبات .so. النشر يحتاج مفتاح رفع (upload keystore) خارج المستودع + أسراره في GitHub Secrets + تفعيل Play App Signing. التفاصيل والقائمة كاملة في `GOOGLE_PLAY_READINESS.md`.

تفعيل أي قالب: انسخه إلى `.github/workflows/` من واجهة GitHub (صلاحية workflows لا تُكتب عبر التكامل).
