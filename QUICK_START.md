# دليل البدء السريع
# Quick Start Guide

## للبدء في دقائق ⚡

### 1. التثبيت السريع

```bash
# استنساخ المشروع
git clone https://github.com/Yoans-Adel/Chatbot-E-commerce-Assistance-bot.git
cd Chatbot-E-commerce-Assistance-bot

# إنشاء بيئة افتراضية
python -m venv venv
source venv/bin/activate  # على Linux/Mac
# أو
venv\Scripts\activate  # على Windows

# تثبيت المكتبات
pip install -r requirements.txt

# نسخ ملف البيئة
cp .env.example .env
```

### 2. اختبار البوت بدون إعداد

```bash
python test_chatbot.py
```

سيقوم هذا الأمر بـ:
- ✅ اختبار جميع وظائف البوت
- ✅ عرض أمثلة على المحادثات
- ✅ اختبار البحث عن المنتجات
- ✅ اختبار إدارة العملاء
- ✅ اختبار التوصيات
- ✅ اختبار تتبع الطلبات

### 3. تشغيل الـ API Server

```bash
python app.py
```

سيعمل السيرفر على: `http://localhost:5000`

### 4. اختبار API من المتصفح أو Postman

**اختبار 1: التحدث مع البوت**
```bash
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": "test123", "message": "السلام عليكم"}'
```

**اختبار 2: البحث عن منتجات**
```bash
curl http://localhost:5000/products?q=تيشيرت
```

**اختبار 3: الحصول على توصيات**
```bash
curl http://localhost:5000/recommendations/test123
```

---

## الاستخدام التفاعلي 💬

بعد تشغيل `python test_chatbot.py`، اختر "yes" للتجربة التفاعلية:

```
👤 You: عايز تيشيرت أبيض
🤖 Bot: لقيت المنتجات دي:
📦 تيشيرت قطن أبيض كلاسيك
💰 السعر: 350 جنيه
...
```

جرب هذه الأوامر:
- `بكام التيشيرت؟`
- `عايز أشوف المنتجات`
- `متوفر مقاس L؟`
- `قارن بين التيشيرت والبنطلون`
- `طرق الدفع`
- `التوصيل`

---

## هيكل الملفات الرئيسية 📁

```
├── app.py                      # Flask API server - ابدأ من هنا
├── chatbot_engine.py          # محرك البوت الرئيسي
├── database_handler.py        # إدارة قاعدة بيانات المنتجات
├── faq_system.py              # نظام الأسئلة الشائعة
├── products.json              # قاعدة بيانات المنتجات
├── test_chatbot.py            # سكريبت الاختبار
└── README.md                  # التوثيق الشامل
```

---

## تعديل المنتجات 🛍️

قم بتعديل ملف `products.json`:

```json
{
  "product_id": "NEW001",
  "name": "اسم المنتج",
  "price": 500,
  "sizes_available": ["S", "M", "L"],
  "stock_quantity": {
    "S": 10,
    "M": 15,
    "L": 20
  },
  "image_url": "رابط الصورة",
  "category": "التصنيف",
  "tags": ["كلمة1", "كلمة2"]
}
```

---

## إضافة أسئلة شائعة جديدة ❓

في ملف `faq_system.py`، أضف في دالة `_load_faqs()`:

```python
'new_category': {
    'patterns': ['كلمة1', 'كلمة2'],
    'answer': 'الإجابة هنا'
}
```

---

## الخطوات التالية 🚀

بعد التأكد من أن كل شيء يعمل:

1. **للاستخدام المحلي**:
   - عدّل ملف `.env` بمعلوماتك
   - أضف منتجاتك الحقيقية في `products.json`
   - خصص الأسئلة الشائعة حسب احتياجك

2. **للنشر على الإنتاج**:
   - راجع [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
   - اختر منصة النشر (Heroku, AWS, Docker)
   - اربط webhooks مع Facebook/Instagram/WhatsApp

3. **لتحسين الأداء**:
   - راجع [EGYPTIAN_DIALECT_GUIDE.md](EGYPTIAN_DIALECT_GUIDE.md)
   - أضف بيانات تدريب حقيقية
   - حدّث الأنماط بناءً على استخدام العملاء

---

## حل المشاكل الشائعة 🔧

### المشكلة: `ModuleNotFoundError`
```bash
pip install -r requirements.txt
```

### المشكلة: `Port already in use`
```bash
# غيّر المنفذ في .env
FLASK_PORT=8000
```

### المشكلة: لا يتعرف على اللغة العربية
تأكد من أن terminal/editor يدعم UTF-8

---

## الموارد المفيدة 📚

- [API Documentation](API_DOCUMENTATION.md) - وثائق API الكاملة
- [README.md](README.md) - التوثيق الشامل
- [Egyptian Dialect Guide](EGYPTIAN_DIALECT_GUIDE.md) - دليل اللهجة المصرية
- [Deployment Guide](DEPLOYMENT_GUIDE.md) - دليل النشر

---

## المساعدة والدعم 💬

- افتح Issue على GitHub للمشاكل التقنية
- راجع التوثيق للأسئلة الشائعة
- تابع التحديثات على المشروع

---

## نصائح للمطورين 👨‍💻

1. **ابدأ بالاختبار**: جرب `test_chatbot.py` أولاً
2. **فهم الكود**: اقرأ `chatbot_engine.py` لفهم آلية العمل
3. **اختبر محلياً**: جرب كل التعديلات قبل النشر
4. **استخدم git**: احفظ نسخة احتياطية من تعديلاتك
5. **راقب اللوقات**: استخدم print() للـ debugging

---

## مثال كامل 🎯

### سيناريو: عميل يريد شراء تيشيرت

```python
from chatbot_engine import ChatbotEngine

chatbot = ChatbotEngine()
user_id = "customer123"

# رسالة 1: التحية
response = chatbot.process_message(user_id, "السلام عليكم")
print(response['text'])

# رسالة 2: الاستفسار
response = chatbot.process_message(user_id, "عايز تيشيرت أبيض")
print(response['text'])

# رسالة 3: السؤال عن السعر
response = chatbot.process_message(user_id, "بكام؟")
print(response['text'])
```

---

**جاهز للبدء؟** 🚀

```bash
python test_chatbot.py
```

أو

```bash
python app.py
```

**بالتوفيق! 🎉**
