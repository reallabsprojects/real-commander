# ریل کامندر | Real Commander
[English](README.md) · [فارسی](README.fa.md)

**پیش‌انتشار 1.0.0-rc.2، فقط سورس و ابزار مشورتی.**

یک هدف، چند اسکیل هماهنگ. ابزار مشورتی هماهنگ‌سازی، مسیریابی متخصص‌های نصب‌شده، ترتیب وابستگی‌ها، بودجهٔ مرحله‌ای و بررسی شواهد است. موتور مستقل یا sandbox نیست.

[Actions](https://github.com/reallabsprojects/real-commander/actions) · [Releases](https://github.com/reallabsprojects/real-commander/releases)

## نصب و آزمون
پوشهٔ `real-commander` را در دایرکتوری تأییدشدهٔ Agent Skills میزبان قرار بده؛ کشف اسکیل را در میزبان بررسی کن. اعتبارسنجی میزبان‌های واقعی هنوز انجام نشده است. ابزار اختیاری آفلاین Python 3.9+ و کتابخانهٔ استاندارد می‌خواهد.

```text
python scripts/commander.py --help
python -m unittest discover -s tests -v
python examples/verify_offline.py
```
نتایج آزمون‌های CI را از بخش Actions همان commit بررسی کن. نمونهٔ مصنوعی مشورتی با ۰ اجرای عامل؛ ادغام و اجرای واقعی میزبان تأیید نشده است.

## محدودیت و حریم خصوصی
میزبان مسئول مجوزها، اجرای واقعی و ایزولاسیون است. دفترچهٔ شواهد اثبات اجرا نیست؛ دادهٔ حساس در آن نگه ندار. خطای JSON یا دفترچه را با [قرارداد فنی](REFERENCE.md) بررسی کن. هیچ تضمین امنیتی، صرفه‌جویی توکن، هزینه یا سرعت وجود ندارد.

## مشارکت
برای باگ یا پیشنهاد، روش تکرار، محیط، خروجی مورد انتظار/واقعی و شواهد پالایش‌شده را ثبت کن. قبل از گزارش امنیتی [SECURITY.md](SECURITY.md) را بخوان. [راهنمای مشارکت](CONTRIBUTING.md) · [نمونه‌ها](EXAMPLES.md) · [گیت انتشار](RELEASE_CHECKLIST.md).

## مجوز
نرم‌افزار و مستندات فنی اصلی: [MIT](LICENSE). حقوق هویت بصری و علائم محفوظ [BRAND-LICENSE.md](BRAND-LICENSE.md). حقوق شخص ثالث: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). هیچ تأیید upstream یا میزبان ادعا نشده. تصاویر و دموی بصری فعلاً در سورس نیستند.
