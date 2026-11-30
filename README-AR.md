# دليل MAKINAA من الهاتف فقط (بدون كمبيوتر)

بعد الخطوات ستحصل على: ① موقع رسمي، ② ملف APK يُبنى تلقائياً في السحابة، ③ نسخة تُثبَّت من المتصفح (PWA).

## أ) فك الضغط
1. افتح تطبيق «الملفات» ← اضغط مطولاً على MAKINAA-GitHub-Upload.zip ← «استخراج / Extract».

## ب) إنشاء حساب ومستودع GitHub
2. من متصفح Chrome ادخل github.com ← Sign up (أو Sign in).
3. اضغط علامة + (أعلى الصفحة) ← New repository.
4. الاسم: makinaa ← اختر Public ← فعّل Add a README ← Create repository.

## ج) رفع الملفات
5. داخل المستودع: Add file ← Upload files.
6. اضغط «choose your files» وحدّد كل الملفات المستخرجة (حدّد الكل دفعة واحدة) ما عدا build.yml.
7. انزل للأسفل واضغط Commit changes.

## د) ملف البناء (الأهم)
8. Add file ← Create new file.
9. في خانة الاسم اكتب بالضبط: .github/workflows/build.yml  (عند كتابة / ينشئ المجلد تلقائياً).
10. افتح ملف build.yml من الهاتف، انسخ كل محتواه والصقه في المحرر.
11. اضغط Commit changes ← Commit directly to the main branch.

## هـ) تفعيل الموقع
12. Settings ← Pages ← في Source اختر «GitHub Actions».
13. ارجع إلى تبويب Actions ← اختر «Build MAKINAA» ← Run workflow (أو ينطلق تلقائياً). انتظر 8–15 دقيقة حتى تظهر علامة ✓ خضراء.
14. رابط موقعك: https://اسم_حسابك.github.io/makinaa/

## و) تثبيت اللعبة
- أندرويد APK: افتح الموقع ← «Download for Android». الحجم الحقيقي يظهر على الزر. عند التثبيت اسمح بـ «مصادر غير معروفة».
- بدون APK (PWA): افتح رابط /play/ في Chrome ← القائمة ⋮ ← «تثبيت التطبيق».
- آيفون: افتح /play/ في Safari ← مشاركة ← «إضافة إلى الشاشة الرئيسية». (لا يوجد ملف تثبيت مباشر لآيفون.)

## ز) التحديث لاحقاً
- لتغيير اللعبة: افتح game.html في GitHub ← أيقونة القلم ← أو Upload بنفس الاسم game.html. يُعاد البناء تلقائياً ويتحدّث الحجم والإصدار.
- إذا ظهر «التطبيق غير مثبت» عند التحديث: احذف النسخة القديمة ثم ثبّت الجديدة (قد تفقد ملفك الشخصي).

## ح) اسم النطاق (اختياري)
Settings ← Pages ← Custom domain ← اكتب نطاقك واتبع تعليمات DNS عند مزوّد النطاق.

## ملاحظات صادقة
- الـ APK من نوع debug موقّع بمفتاح مؤقت، يصلح للتوزيع المباشر. للنشر في Google Play تحتاج مفتاح توقيع خاص بك.
- لم أستطع اختبار بناء الـ APK هنا؛ إن فشل الـ workflow أرسل لي نص الخطأ من تبويب Actions.
- الاسم البرمجي للتطبيق com.makinaa.game (يمكن تغييره في capacitor.config.json).
- اللعب المتعدد على الإنترنت يحتاج اتصالاً؛ اللعب ضد البوتات يعمل دون إنترنت.
- يجب استبدال بريد التواصل في أسفل الموقع وصفحة privacy.html.

## تحديث: الاتجاه، الأداء، مقدمة «Developed by zayd»
- ارفع الملفات المعدّلة بنفس أسمائها (Add file ← Upload files): game.html, index.html, package.json, play-manifest.webmanifest, play-sw.js.
- افتح .github/workflows/build.yml واستبدل محتواه بمحتوى build.yml.txt ثم Commit.
- بعد انتهاء البناء ثبّت الـ APK الجديد فوق القديم (أو احذف القديم إن رفض التحديث).
