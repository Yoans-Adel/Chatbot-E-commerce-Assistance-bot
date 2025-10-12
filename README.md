# E-commerce Chatbot Assistance Bot 🤖🛍️

[![Deployment Ready](https://img.shields.io/badge/Deployment-Ready-brightgreen)](DEPLOYMENT_INSTRUCTIONS.md)
[![Documentation](https://img.shields.io/badge/Docs-Complete-blue)](INDEX.md)
[![Hugging Face](https://img.shields.io/badge/🤗-Hugging%20Face-yellow)](HUGGINGFACE_DEPLOYMENT.md)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-success)](IMPLEMENTATION_COMPLETE.md)

نظام ذكي لمساعدة العملاء في متجر الملابس الإلكتروني، يدعم اللهجة المصرية ومتكامل مع منصات التواصل الاجتماعي.

---

## 🎯 QUICK START - Deploy in 10 Minutes!

**✅ Project Status:** VERIFIED & READY FOR DEPLOYMENT

### For New Users - Start Here:
1. **📖 Read:** [WHAT_IS_NEEDED.md](WHAT_IS_NEEDED.md) - Quick overview of what to do
2. **⚡ Deploy:** [QUICK_DEPLOY.md](QUICK_DEPLOY.md) - 10-minute deployment guide
3. **✅ Verify:** [DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md) - Check everything works

### For Detailed Understanding:
1. **📘 Read:** [COMPLETE_EXPLANATION.md](COMPLETE_EXPLANATION.md) - Comprehensive project guide
2. **🚀 Deploy:** [DEPLOYMENT_INSTRUCTIONS.md](DEPLOYMENT_INSTRUCTIONS.md) - Step-by-step deployment
3. **📊 Review:** [VERIFICATION_REPORT.md](VERIFICATION_REPORT.md) - Complete verification results

---

> **📋 [Documentation Index](INDEX.md)** - Complete navigation guide to all project files
>> 
> **🚀 [READY TO DEPLOY](WHAT_IS_NEEDED.md)** - Everything you need to know to deploy now!
> 
> **📘 [Complete Explanation](COMPLETE_EXPLANATION.md)** - Comprehensive guide to everything

## 📚 Documentation Quick Links

### 🚀 **NEW: Deployment Guides**
- **[🎯 What's Needed](WHAT_IS_NEEDED.md)** - Quick overview for deploying now
- **[⚡ Quick Deploy](QUICK_DEPLOY.md)** - 10-minute deployment guide
- **[📘 Complete Explanation](COMPLETE_EXPLANATION.md)** - Everything explained in detail
- **[🚀 Deployment Instructions](DEPLOYMENT_INSTRUCTIONS.md)** - Step-by-step Hugging Face deployment
- **[✅ Deployment Checklist](DEPLOYMENT_CHECKLIST.md)** - Pre-deployment verification
- **[📊 Verification Report](VERIFICATION_REPORT.md)** - Complete verification results
- **[📋 Deployment Summary](DEPLOYMENT_SUMMARY.md)** - What was done and status
- **[📁 Project Organization](PROJECT_ORGANIZATION.md)** - Detailed file structure

### 📖 Essential Documentation
- **📁 [Project Structure](PROJECT_STRUCTURE.md)** - Complete file organization guide
- **🤝 [Contributing Guide](CONTRIBUTING.md)** - How to contribute to the project
- **🔧 [Troubleshooting](TROUBLESHOOTING.md)** - Common issues and solutions
- **🚀 [Quick Start](QUICK_START.md)** - Get started in 5 minutes
- **📖 [API Documentation](API_DOCUMENTATION.md)** - Complete API reference
- **🌍 [Deployment Guide](DEPLOYMENT_GUIDE.md)** - Production deployment

## المميزات الرئيسية ✨

### المرحلة الأولى - الأساسيات
- ✅ **نظام الأسئلة الشائعة (FAQs)**: إجابات ذكية بالعامية المصرية
- ✅ **قاعدة بيانات المنتجات**: عرض معلومات المنتجات (الاسم، السعر، المقاس، الصورة)
- ✅ **بحث ذكي**: البحث عن المنتجات بالاسم أو التصنيف أو الكلمات المفتاحية
- ✅ **مقارنة المنتجات**: مقارنة المنتجات حسب السعر أو المواصفات
- ✅ **فحص التوفر**: التحقق من توفر المنتج والمقاسات المتاحة

### المرحلة الثانية - الأتمتة والتكامل
- ✅ **التكامل مع منصات التواصل**: دعم Facebook Messenger و Instagram و WhatsApp
- ✅ **إدارة العملاء المحتملين**: تتبع مراحل العملاء ووضع التصنيفات
- ✅ **نظام تتبع الطلبات**: متابعة حالة الطلبات والشحن
- ✅ **اقتراح المنتجات**: توصيات ذكية بناءً على سلوك العميل
- ✅ **معالجة الوسائط المتعددة**: دعم الرسائل الصوتية والصور والسكرين شوت

## التثبيت والإعداد 🚀

### المتطلبات
- Python 3.8 أو أحدث
- pip (مدير حزم Python)

### خطوات التثبيت

1. **استنساخ المشروع**
```bash
git clone https://github.com/Yoans-Adel/Chatbot-E-commerce-Assistance-bot.git
cd Chatbot-E-commerce-Assistance-bot
```

2. **إنشاء بيئة افتراضية**
```bash
python -m venv venv
source venv/bin/activate  # على Linux/Mac
# أو
venv\Scripts\activate  # على Windows
```

3. **تثبيت المكتبات المطلوبة**
```bash
pip install -r requirements.txt
```

4. **إعداد ملف البيئة**
```bash
cp .env.example .env
```

ثم قم بتعديل ملف `.env` وأضف مفاتيح API الخاصة بك:
```env
# Facebook/Instagram
FACEBOOK_PAGE_ACCESS_TOKEN=your_token_here
FACEBOOK_VERIFY_TOKEN=your_verify_token
INSTAGRAM_ACCESS_TOKEN=your_instagram_token

# WhatsApp
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_ACCESS_TOKEN=your_whatsapp_token

# Server
FLASK_PORT=5000
DEBUG_MODE=True
```

5. **تشغيل السيرفر**
```bash
python app.py
```

السيرفر سيعمل على: `http://localhost:5000`

## الاستخدام 📱

### 1. التحدث مع البوت مباشرة

```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user123",
    "message": "عايز تيشيرت قطن"
  }'
```

### 2. البحث عن المنتجات

```bash
# البحث بالنص
curl "http://localhost:5000/products?q=تيشيرت"

# البحث بالتصنيف
curl "http://localhost:5000/products?category=T-shirts"

# البحث بنطاق السعر
curl "http://localhost:5000/products?min_price=300&max_price=500"
```

### 3. فحص توفر المنتج

```bash
curl "http://localhost:5000/products/TS001/availability?size=L"
```

### 4. الحصول على توصيات

```bash
curl "http://localhost:5000/recommendations/user123?limit=5"
```

### 5. إنشاء طلب

```bash
curl -X POST http://localhost:5000/orders \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user123",
    "items": [
      {
        "product_id": "TS001",
        "name": "تيشيرت قطن أبيض",
        "quantity": 2,
        "size": "L",
        "price": 350
      }
    ],
    "customer_info": {
      "name": "أحمد محمد",
      "phone": "01234567890",
      "address": "القاهرة، مصر"
    }
  }'
```

### 6. تتبع الطلب

```bash
curl "http://localhost:5000/orders/ORD-20231201-ABC123"
```

## هيكل المشروع 📂

```
Chatbot-E-commerce-Assistance-bot/
├── app.py                          # Flask API server
├── chatbot_engine.py               # محرك البوت الرئيسي
├── database_handler.py             # معالج قاعدة البيانات
├── faq_system.py                   # نظام الأسئلة الشائعة
├── lead_manager.py                 # إدارة العملاء المحتملين
├── recommendation_engine.py        # محرك التوصيات
├── order_tracker.py                # نظام تتبع الطلبات
├── social_media_integration.py     # التكامل مع وسائل التواصل
├── data/                           # بيانات النظام
│   ├── products.json               # قاعدة بيانات المنتجات
│   ├── leads.json                  # بيانات العملاء المحتملين
│   ├── interactions.json           # سجل التفاعل مع العملاء
│   └── templates/                  # قوالب لإنشاء البيانات تلقائياً
│       ├── leads.json.template
│       ├── interactions.json.template
│       └── orders.json.template
├── docs/                           # التوثيق والمراجع
│   ├── API_DOCUMENTATION.md
│   ├── PROJECT_STRUCTURE.md
│   └── ...
├── logs/                           # ملفات السجلات عند التشغيل
├── tests/                          # اختبارات الوحدة والتكامل
│   ├── test_chatbot.py
│   └── ...
├── requirements.txt                # المكتبات المطلوبة
├── .env.example                    # مثال لملف البيئة
└── README.md                       # هذا الملف
```

## نماذج الاستخدام 💬

### مثال 1: السؤال عن السعر
```
العميل: بكام التيشيرت؟
البوت: عندنا منتجات بأسعار مختلفة. ممكن تقولي اسم المنتج اللي عايزه وهقولك السعر بالظبط؟ 💰
```

### مثال 2: البحث عن منتج
```
العميل: عايز بنطلون جينز
البوت: لقيت المنتجات دي:

📦 بنطلون جينز أزرق
💰 السعر: 600 جنيه
📏 المقاسات المتاحة: 30, 32, 34, 36
✅ المخزون: 30 (15 قطعة), 32 (20 قطعة), 34 (10 قطعة), 36 (5 قطعة)
```

### مثال 3: مقارنة المنتجات
```
العميل: قارن بين التيشيرت والقميص
البوت: مقارنة المنتجات (من الأرخص للأغلى):

1. تيشيرت قطن أبيض كلاسيك
   💰 السعر: 350 جنيه
   📏 المقاسات: M, L, XL
   ✅ متوفر

2. قميص كاروهات
   💰 السعر: 450 جنيه
   📏 المقاسات: S, M, L
   ✅ متوفر

📊 الفرق في السعر: 100 جنيه
```

## تصنيفات العملاء 🏷️

النظام يصنف العملاء تلقائياً إلى:

- **Hot** 🔥: جاهز للشراء
- **Warm** 🌡️: مهتم لكن يحتاج متابعة
- **Cold** ❄️: غير مهتم
- **Annoying** 🚫: رسائل متكررة أو مزعجة
- **VIP** 👑: عميل مهم
- **Returning** 🔄: عميل عائد

## مراحل العملاء 📊

- **New**: عميل جديد
- **Contacted**: تم التواصل معه
- **Interested**: أبدى اهتمام
- **Negotiating**: في مرحلة التفاوض
- **Converted**: تم الشراء
- **Lost**: فقدنا العميل

## Webhooks للمنصات الاجتماعية 🔗

### Facebook Messenger
```
Webhook URL: https://your-domain.com/webhook/facebook
Verify Token: [your_verify_token]
```

### Instagram
```
Webhook URL: https://your-domain.com/webhook/instagram
Verify Token: [your_verify_token]
```

### WhatsApp
```
Webhook URL: https://your-domain.com/webhook/whatsapp
Verify Token: [your_verify_token]
```

## التطوير المستقبلي 🔮

- [x] ✅ **إضافة AI/ML لفهم أفضل للعامية المصرية** - تم! (egyptian_nlp.py)
- [x] ✅ **تحويل الرسائل الصوتية إلى نص** - تم! (speech_to_text.py)
- [x] ✅ **واجهة Gradio للنشر على Hugging Face** - تم! (gradio_app.py)
- [ ] تكامل مع نظام الدفع الإلكتروني
- [ ] لوحة تحكم إدارية (Dashboard)
- [ ] تحليلات وتقارير متقدمة
- [ ] دعم لغات إضافية
- [ ] تكامل مع أنظمة CRM
- [ ] التعرف على المنتجات من الصور

## المميزات الجديدة ✨ NEW

### 🎨 واجهة Gradio للنشر السريع
```bash
python gradio_app.py
```
- واجهة ويب سهلة الاستخدام
- جاهزة للنشر على Hugging Face Spaces
- دعم المحادثات التفاعلية
- عرض كتالوج المنتجات

### 🧠 معالجة متقدمة للهجة المصرية
```python
from egyptian_nlp import get_nlp_processor

nlp = get_nlp_processor()
analysis = nlp.analyze_message("عايز تيشيرت أزرق مقاس لارج")
# يفهم: المنتج، اللون، المقاس، السعر، النية
```

### 🎤 تحويل الصوت إلى نص
```python
from speech_to_text import transcribe_voice_message

result = transcribe_voice_message("voice.wav", language="ar-EG")
if result['success']:
    print(result['text'])
```

### 📚 أدلة شاملة
- **HUGGINGFACE_DEPLOYMENT.md** - دليل النشر على Hugging Face
- **SOCIAL_MEDIA_TESTING.md** - دليل اختبار المنصات الاجتماعية

## المساهمة 🤝

نرحب بمساهماتكم! لإضافة ميزة جديدة أو إصلاح خطأ:

1. Fork المشروع
2. أنشئ branch جديد (`git checkout -b feature/AmazingFeature`)
3. Commit تغييراتك (`git commit -m 'Add some AmazingFeature'`)
4. Push إلى Branch (`git push origin feature/AmazingFeature`)
5. افتح Pull Request

## الترخيص 📄

هذا المشروع مفتوح المصدر ومتاح للاستخدام التجاري والشخصي.

## الدعم 💬

للمساعدة أو الاستفسارات:
- افتح Issue على GitHub
- تواصل عبر البريد الإلكتروني

## شكر خاص 🙏

شكراً لاستخدامك هذا البوت! نأمل أن يساعدك في تحسين خدمة العملاء وزيادة المبيعات.

---

صُنع بـ ❤️ في مصر
