# 🚀 Hugging Face Spaces Deployment Guide

دليل شامل لنشر البوت على Hugging Face Spaces

## Prerequisites | المتطلبات

- حساب على [Hugging Face](https://huggingface.co/)
- Git مثبت على جهازك
- كل ملفات المشروع جاهزة

## Step-by-Step Deployment | خطوات النشر

### 1. إنشاء Space جديد على Hugging Face

1. اذهب إلى https://huggingface.co/spaces
2. اضغط "Create new Space"
3. اختر اسم مناسب مثل: `ecommerce-chatbot-egypt`
4. اختر **Gradio** كنوع SDK
5. اختر **Public** أو **Private** حسب تفضيلك
6. اضغط "Create Space"

### 2. رفع الملفات إلى Space

#### الطريقة الأولى: عبر Git (مفضلة)

```bash
# استنساخ الـ Space
git clone https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
cd YOUR_SPACE_NAME

# نسخ ملفات المشروع
cp /path/to/your/project/*.py .
cp /path/to/your/project/products.json .
cp /path/to/your/project/requirements.txt .

# إنشاء ملف README.md (مهم لـ Spaces)
cat > README.md << 'EOF'
---
title: E-commerce Chatbot
emoji: 🤖
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 4.19.2
app_file: gradio_app.py
pinned: false
license: mit
---

# E-commerce Chatbot - بوت التجارة الإلكترونية

مساعدك الذكي للتسوق! يفهم اللهجة المصرية ويساعدك في اختيار المنتجات.

## How to Use
اكتب رسالتك بالعامية المصرية وستحصل على رد فوري!
EOF

# رفع التغييرات
git add .
git commit -m "Initial deployment"
git push
```

#### الطريقة الثانية: عبر واجهة الويب

1. اذهب إلى Space الخاص بك
2. اضغط "Files" ثم "Add file"
3. ارفع الملفات التالية:
   - `gradio_app.py`
   - `chatbot_engine.py`
   - `database_handler.py`
   - `faq_system.py`
   - `lead_manager.py`
   - `recommendation_engine.py`
   - `order_tracker.py`
   - `social_media_integration.py`
   - `speech_to_text.py`
   - `egyptian_nlp.py`
   - `config.py`
   - `products.json`
   - `requirements.txt`

### 3. تكوين الـ Space

تأكد من أن ملف `README.md` في الـ Space يحتوي على:

```yaml
---
title: E-commerce Chatbot
emoji: 🤖
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 4.19.2
app_file: gradio_app.py
pinned: false
license: mit
---
```

### 4. الانتظار حتى يتم البناء

- Hugging Face Spaces سيقوم تلقائياً ببناء التطبيق
- قد يستغرق الأمر 2-5 دقائق
- يمكنك متابعة التقدم في تبويب "Logs"

### 5. اختبار التطبيق

بمجرد اكتمال البناء:
1. اذهب إلى تبويب "App"
2. جرب البوت بكتابة رسالة مثل "عايز تيشيرت"
3. تأكد من أن كل شيء يعمل بشكل صحيح

## إعدادات متقدمة | Advanced Settings

### Environment Variables

إذا كنت تريد استخدام API keys للمنصات الاجتماعية:

1. اذهب إلى "Settings" في Space
2. أضف Environment Variables:
   ```
   FACEBOOK_PAGE_ACCESS_TOKEN=your_token
   FACEBOOK_VERIFY_TOKEN=your_verify_token
   INSTAGRAM_ACCESS_TOKEN=your_token
   WHATSAPP_ACCESS_TOKEN=your_token
   ```

### Hardware

- الإعداد الافتراضي (CPU) كافٍ لهذا التطبيق
- يمكنك الترقية إلى GPU إذا كنت تستخدم نماذج AI ثقيلة

### Persistent Storage

- الملفات JSON (products.json, leads.json, etc.) لن تُحفظ بين إعادات التشغيل
- للتخزين الدائم، استخدم Hugging Face Datasets أو قاعدة بيانات خارجية

## استكشاف الأخطاء | Troubleshooting

### المشكلة: البوت لا يبدأ

**الحل:**
1. تحقق من "Logs" للأخطاء
2. تأكد من أن جميع الملفات موجودة
3. تحقق من `requirements.txt` للتبعيات الصحيحة

### المشكلة: خطأ في استيراد الملفات

**الحل:**
```python
# في gradio_app.py، استخدم مسارات نسبية
from chatbot_engine import ChatbotEngine
# بدلاً من
from .chatbot_engine import ChatbotEngine
```

### المشكلة: Speech Recognition لا يعمل

**الحل:**
- Speech recognition قد لا يعمل في بيئة Hugging Face Spaces
- البديل: استخدم API خارجي مثل Google Speech-to-Text API
- أو قم بتعطيل الميزة في `config.py`:
  ```python
  'enable_voice_support': False
  ```

### المشكلة: الملفات JSON لا تُحفظ

**الحل:**
- هذا سلوك طبيعي في Hugging Face Spaces
- للتخزين الدائم:
  1. استخدم Hugging Face Datasets
  2. أو قاعدة بيانات خارجية مثل MongoDB Atlas (مجاني)
  3. أو خدمة Firebase

## تحديث التطبيق | Updating the App

```bash
# داخل مجلد الـ Space
git pull  # جلب التحديثات (إن وجدت)

# تعديل الملفات
# ... قم بالتعديلات المطلوبة ...

# رفع التغييرات
git add .
git commit -m "Update chatbot features"
git push
```

## مشاركة التطبيق | Sharing

بعد النشر، يمكنك مشاركة الرابط:
```
https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
```

أو استخدام iframe في موقعك:
```html
<iframe
  src="https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space"
  frameborder="0"
  width="850"
  height="450"
></iframe>
```

## نصائح للأداء الأفضل | Performance Tips

1. **تقليل حجم الملفات**: استخدم نماذج AI صغيرة
2. **Caching**: استخدم `@st.cache_data` في Streamlit أو مكافئه في Gradio
3. **تحسين الاستجابة**: قلل العمليات المعقدة
4. **الصور**: استخدم روابط خارجية بدلاً من تخزين الصور محلياً

## الخلاصة | Summary

✅ البوت الآن منشور على Hugging Face Spaces
✅ يمكن الوصول إليه من أي مكان
✅ مجاني بالكامل
✅ تحديثات تلقائية عند push

---

**للمزيد من المساعدة:**
- [Hugging Face Spaces Documentation](https://huggingface.co/docs/hub/spaces)
- [Gradio Documentation](https://gradio.app/docs/)
