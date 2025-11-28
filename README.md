# quran_project
# quran_project

مشروع لتحليل النصوص القرآنية باستخدام معالجة اللغة الطبيعية (NLP).

---

## 🚀 البدء السريع (Quickstart)

لتشغيل المشروع محليًا:

```bash
# 1. انزل المشروع
git clone https://github.com/rabiia/quran_project.git
cd quran_project

# 2. أنْشِئ بيئة افتراضية
python -m venv .venv

# 3. فعّل البيئة
#   - على ويندوز:
.venv\Scripts\Activate.ps1
#   - على ماك/لينكس:
# source .venv/bin/activate

# 4. ثبّت المتطلبات
pip install -r requirements.txt

# 5. شغّل مثالًا أوليًا
python scripts/run_example.py
qasd_project/
├── src/                # كود المصدر الرئيسي
├── scripts/            # سكربتات تشغيل (مثل run_example.py)
├── tests/              # اختبارات الوحدة
├── config/             # ملفات الإعدادات
├── data/               # البيانات ( rawData + processed)
├── requirements.txt    # المكتبات المطلوبة
├── .gitignore
└── README.md

## 🚀 البدء السريع (Quickstart)
# qasd_project

مشروع لتحليل النصوص القرآنية باستخدام معالجة اللغة الطبيعية (NLP).

---

## 🚀 البدء السريع (Quickstart)

لتشغيل المشروع محليًا:

```bash
# 1. انزل المشروع
git clone https://github.com/rabiia/quran_project.git
cd quran_project

# 2. أنْشِئ بيئة افتراضية
python -m venv .venv

# 3. فعّل البيئة
#   - على ويندوز:
.venv\Scripts\Activate.ps1
#   - على ماك/لينكس:
# source .venv/bin/activate

# 4. ثبّت المتطلبات
pip install -r requirements.txt

# 5. شغّل مثالًا أوليًا
python scripts/run_example.py


quran_project/
├── src/                # الكود الرئيسي لتحليل النصوص
│   - كل ملف يحمل رأس وصفي يشرح الغرض والاعتمادات
├── scripts/            # سكربتات تشغيل وتجارب أولية
│   - run_example.py: يختبر البيئة ويُظهر أول نتيجة
│   - كل سكربت فيه --help و --self-check و --repair
├── tests/              # اختبارات الوحدة والتكامل
│   - تمنع التشغيل إذا فشلت
├── config/             # ملفات إعدادات بصيغة YAML/JSON
│   - تحدد المسارات والخيارات
├── data/               # البيانات الخام والمعالجة
│   - raw/ و processed/ مع تحقق تجزئات
├── docs/               # التوثيق وأطلس الأكواد
│   - code-atlas/: فهرس للأوامر والوظائف
├── manifests/          # قفل نسخ وتجزئات ومرايا تحميل
├── requirements.txt    # المكتبات المطلوبة مع نسخ محددة
├── Makefile            # نقطة دخول موحّدة للتشغيل
├── bootstrap.sh        # سكربت إصلاح وتهيئة أولية
├── .gitignore          # تجاهل الملفات غير المهمة
└── README.md           # هذا الملف (واجهة المشروع)
