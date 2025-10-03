# كيفية تثبيت Python على Windows

## الخطوة 1: تحميل Python
1. اذهب إلى: https://www.python.org/downloads/
2. انقر على "Download Python 3.x.x" (أحدث إصدار)
3. احفظ الملف على جهازك

## الخطوة 2: تثبيت Python
1. انقر مرتين على ملف التثبيت الذي تم تحميله
2. **مهم جداً**: تأكد من تحديد "Add Python to PATH" في أسفل نافذة التثبيت
3. انقر على "Install Now"
4. انتظر حتى انتهاء التثبيت
5. انقر على "Close"

## الخطوة 3: التحقق من التثبيت
1. افتح Command Prompt (cmd) أو PowerShell
2. اكتب: `python --version`
3. يجب أن تظهر رسالة مثل: `Python 3.x.x`

## الخطوة 4: تشغيل CryptoText
بعد تثبيت Python بنجاح:
1. انقر مرتين على `install.bat` لتثبيت المتطلبات
2. انقر مرتين على `run.bat` لتشغيل التطبيق

## استكشاف الأخطاء

### إذا ظهرت رسالة "python is not recognized"
- تأكد من تحديد "Add Python to PATH" أثناء التثبيت
- أعد تشغيل Command Prompt بعد التثبيت
- جرب إعادة تثبيت Python مع تحديد PATH

### إذا ظهرت رسالة "pip is not recognized"
- تأكد من تثبيت Python من الموقع الرسمي
- جرب: `python -m pip --version`
- إذا لم يعمل، أعد تثبيت Python

### إذا فشل تثبيت المكتبات
- تأكد من اتصالك بالإنترنت
- جرب: `python -m pip install -r requirements.txt`
- تأكد من أن Python محدث

## الدعم
إذا واجهت أي مشاكل، تأكد من:
1. استخدام أحدث إصدار من Python
2. تحديد "Add Python to PATH" أثناء التثبيت
3. إعادة تشغيل Command Prompt بعد التثبيت
