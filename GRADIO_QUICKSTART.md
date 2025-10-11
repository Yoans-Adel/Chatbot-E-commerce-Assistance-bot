# 🚀 Quick Start Guide for Gradio Interface

دليل سريع لتشغيل واجهة Gradio

## Prerequisites | المتطلبات الأساسية

```bash
# Install Python 3.8 or higher
python --version

# Install dependencies
pip install -r requirements.txt
```

## Running Locally | التشغيل محلياً

### Option 1: Basic Launch (الطريقة الأساسية)

```bash
python gradio_app.py
```

سيعمل التطبيق على: http://localhost:7860

### Option 2: With Public Link (مع رابط عام)

```python
# في gradio_app.py، قم بتعديل السطر الأخير:
demo.launch(
    share=True,  # Creates public link
    server_name="0.0.0.0",
    server_port=7860
)
```

ثم شغل:
```bash
python gradio_app.py
```

ستحصل على رابط عام مثل: https://xxxxx.gradio.live

## Using the Interface | استخدام الواجهة

### 1. Chat Tab | تبويب المحادثة

- اكتب رسالتك في مربع النص
- يمكنك اختيار معرف مستخدم أو تركه فارغاً
- اضغط "إرسال" أو Enter
- جرب الأمثلة الجاهزة

**أمثلة للرسائل:**
```
عايز تيشيرت قطن
بكام البنطلون؟
عندك جاكيتات؟
محتاج مساعدة
```

### 2. Product Catalog Tab | تبويب كتالوج المنتجات

- يعرض جميع المنتجات المتاحة
- اضغط "تحديث الكتالوج" لتحديث القائمة

### 3. FAQ Tab | تبويب الأسئلة الشائعة

- معلومات عن المتجر
- سياسات الشحن والإرجاع
- طرق الدفع

### 4. About Tab | تبويب معلومات

- معلومات عن البوت
- التقنيات المستخدمة
- قدرات النظام

## Customization | التخصيص

### تغيير المنتجات

عدّل ملف `products.json`:
```json
{
  "products": [
    {
      "product_id": "TS001",
      "name": "تيشيرت جديد",
      "price": 400,
      "category": "T-shirts",
      ...
    }
  ]
}
```

### تغيير الإعدادات

عدّل ملف `config.py`:
```python
CHATBOT_CONFIG = {
    'max_products_per_response': 5,
    'enable_voice_support': True,
    'enable_egyptian_nlp': True,
    ...
}
```

### تغيير الشكل

في `gradio_app.py`، عدّل theme:
```python
with gr.Blocks(title="...", theme=gr.themes.Soft()) as demo:
    # or use: theme=gr.themes.Monochrome()
    # or use: theme=gr.themes.Glass()
```

## Deploying to Hugging Face Spaces | النشر على Hugging Face

اتبع الخطوات في **HUGGINGFACE_DEPLOYMENT.md**

باختصار:
1. أنشئ Space جديد على Hugging Face
2. ارفع الملفات
3. تأكد من وجود README.md بالتكوين الصحيح
4. انتظر حتى يكتمل البناء
5. جرب التطبيق!

## Testing | الاختبار

### اختبار التطبيق محلياً

```bash
# Test implementation
python test_implementation.py

# Test Egyptian NLP
python egyptian_nlp.py

# Test chatbot engine
python -c "
from chatbot_engine import ChatbotEngine
bot = ChatbotEngine()
response = bot.process_message('test', 'عايز تيشيرت')
print(response['text'])
"
```

### اختبار المنصات الاجتماعية

راجع **SOCIAL_MEDIA_TESTING.md** للتفاصيل الكاملة.

## Troubleshooting | حل المشاكل

### مشكلة: Port already in use

```bash
# Use different port
# في gradio_app.py:
demo.launch(server_port=7861)  # بدلاً من 7860
```

### مشكلة: Module not found

```bash
# تأكد من تثبيت جميع المكتبات
pip install -r requirements.txt

# أو ثبت المكتبة المفقودة مباشرة
pip install gradio
```

### مشكلة: Arabic text not displaying correctly

```bash
# Install Arabic fonts support
# على Ubuntu/Debian:
sudo apt-get install fonts-arabeyes fonts-farsiweb

# على macOS:
# Arabic fonts are included by default
```

### مشكلة: Speech recognition not working

```bash
# Install audio dependencies
pip install SpeechRecognition pydub pyaudio

# على Ubuntu/Debian:
sudo apt-get install portaudio19-dev python3-pyaudio

# على macOS:
brew install portaudio
```

## Performance Tips | نصائح للأداء

1. **تقليل المنتجات المعروضة:**
   ```python
   CHATBOT_CONFIG = {
       'max_products_per_response': 3  # بدلاً من 5
   }
   ```

2. **تعطيل الميزات غير المستخدمة:**
   ```python
   FEATURES = {
       'voice_messages': False,  # إذا لم تستخدم الصوت
       'image_recognition': False,
   }
   ```

3. **استخدام Caching:**
   - Gradio يخزن النتائج تلقائياً
   - لا حاجة لإعدادات إضافية

## Advanced Usage | الاستخدام المتقدم

### استخدام API بدلاً من الواجهة

```python
# Start Flask API instead
python app.py

# Then access via API
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user123", "message": "عايز تيشيرت"}'
```

### استخدام مع Docker

```bash
# Create Dockerfile (not included yet)
# Then:
docker build -t ecommerce-chatbot .
docker run -p 7860:7860 ecommerce-chatbot
```

## Next Steps | الخطوات التالية

1. ✅ جرب الواجهة محلياً
2. ✅ اختبر بأمثلة مختلفة
3. ✅ خصص المنتجات والإعدادات
4. 🚀 انشر على Hugging Face Spaces
5. 📱 ربط بمنصات التواصل الاجتماعي
6. 📊 راقب الأداء والتحليلات

## Resources | المصادر

- [Gradio Documentation](https://gradio.app/docs/)
- [Hugging Face Spaces](https://huggingface.co/spaces)
- [Project GitHub](https://github.com/Yoans-Adel/Chatbot-E-commerce-Assistance-bot)

---

**Need Help? | تحتاج مساعدة؟**
- Open an issue on GitHub
- Check SOCIAL_MEDIA_TESTING.md for integration help
- See HUGGINGFACE_DEPLOYMENT.md for deployment help
