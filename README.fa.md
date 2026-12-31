# ریل کامندر | Real Commander
[English](README.md) · [فارسی](README.fa.md)

**پیش‌انتشار آزمایشی 1.0.0-rc.2، فقط سورس و ابزار مشورتی؛ میزبان واقعی تأیید نشده.**

[سایت پروژه](https://reallabsprojects.github.io/real-commander/fa.html) · [دانلود و هش‌ها](https://github.com/reallabsprojects/real-commander/releases/tag/v1.0.0-rc.2) · [CI دقیق انتشار](https://github.com/reallabsprojects/real-commander/actions/runs/52924002020)

![هویت اصلی تأییدشده ریل کامندر — نشان Relay Bird](https://reallabsprojects.github.io/real-commander/assets/brand/github-social-preview.png)

*نمایش هویت تأییدشده جدا از سورس MIT است؛ حقوق هویت محفوظ. [شرایط استفاده](https://reallabsprojects.github.io/real-commander/assets/brand/BRAND-ASSET-NOTICE.txt).*

![دموی فنی تألیفی از نمونهٔ مصنوعی، بدون اجرای عامل](https://reallabsprojects.github.io/real-commander/assets/advisory-fixture.gif)

*دمو اجرای واقعی میزبان نیست؛ نشان اصلی فقط برای معرفی پروژه در سایت و README نمایش داده می‌شود و در آرشیو سورس MIT نیست.*

یک هدف، چند اسکیل هماهنگ. ابزار مشورتی هماهنگ‌سازی، مسیریابی متخصص‌های نصب‌شده، ترتیب وابستگی‌ها، بودجهٔ مرحله‌ای و بررسی شواهد است. موتور مستقل یا sandbox نیست.

[Actions](https://github.com/reallabsprojects/real-commander/actions) · [Releases](https://github.com/reallabsprojects/real-commander/releases)

## نصب و آزمون
پوشهٔ `real-commander` را در دایرکتوری تأییدشدهٔ Agent Skills میزبان قرار بده؛ کشف اسکیل را در میزبان بررسی کن. اعتبارسنجی میزبان‌های واقعی هنوز انجام نشده است. ابزار اختیاری آفلاین Python 3.9+ و کتابخانهٔ استاندارد می‌خواهد؛ نسخهٔ دارای پشتیبانی امنیتی مانند 3.12 را استفاده کن. 3.9 فقط آزمون سازگاری قدیمی است.

```text
python scripts/commander.py --help
python -m unittest discover -s tests -v
python examples/verify_offline.py
```
نتایج آزمون‌های CI را از بخش Actions همان commit بررسی کن. نمونهٔ مصنوعی مشورتی با ۰ اجرای عامل؛ اعتبارسنج ساختار اسکیل Codex موفق بود؛ کشف اسکیل در آزمون محلی ایزوله OpenCode 2.4.5 تأیید نشد. اجرای عامل یا ادغام میزبان تأیید نشده؛ CLI پایتون مسیر تست‌شده است.

## محدودیت و حریم خصوصی
میزبان مسئول مجوزها، اجرای واقعی و ایزولاسیون است. دفترچهٔ شواهد اثبات اجرا نیست؛ دادهٔ حساس در آن نگه ندار. خطای JSON یا دفترچه را با [قرارداد فنی](REFERENCE.md) بررسی کن. هیچ تضمین امنیتی، صرفه‌جویی توکن، هزینه یا سرعت وجود ندارد.

## مشارکت
برای باگ یا پیشنهاد، روش تکرار، محیط، خروجی مورد انتظار/واقعی و شواهد پالایش‌شده را ثبت کن. قبل از گزارش امنیتی [SECURITY.md](SECURITY.md) را بخوان. [راهنمای مشارکت](CONTRIBUTING.md) · [نمونه‌ها](EXAMPLES.md) · [گیت انتشار](RELEASE_CHECKLIST.md).

## مجوز
نرم‌افزار و مستندات فنی اصلی: [MIT](LICENSE). حقوق هویت بصری و علائم محفوظ [BRAND-LICENSE.md](BRAND-LICENSE.md). حقوق شخص ثالث: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). هیچ تأیید upstream یا میزبان ادعا نشده. تصاویر هویت بصری در سایت نمایش داده می‌شوند، نه در آرشیو سورس MIT.
