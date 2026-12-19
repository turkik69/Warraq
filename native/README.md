# بناء iOS — ورّاق

لا يوجد مشروع Xcode ملتزم؛ قالب `native/ci/native-ios.yml` يولّد مشروع Capacitor 8 على مشغّل macOS في GitHub Actions: ينسخ أصول الويب إلى www، يثبّت Capacitor، يضيف منصة iOS، يضبط أوصاف الأذونات العربية (صور/كاميرا/موقع) ومعرف الحزمة com.turkik69.warraq، ثم يبني للمحاكي دون توقيع ويرفع الناتج.

تفعيل القالب: انسخه إلى `.github/workflows/native-ios.yml` من واجهة GitHub (صلاحية workflows لا تُكتب عبر التكامل).

البناء الموقّع للنشر يحتاج حساب Apple Developer وشهادة توزيع وملف توفير App Store تُحفظ في GitHub Secrets، ثم أرشفة وتصدير IPA ورفعه إلى App Store Connect/TestFlight.
