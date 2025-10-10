# 📱 Social Media Integration Testing Guide

دليل شامل لاختبار التكامل مع Facebook و Instagram و WhatsApp

## Table of Contents | جدول المحتويات

1. [Facebook Messenger Testing](#facebook-messenger)
2. [Instagram Direct Messages Testing](#instagram-direct)
3. [WhatsApp Business Testing](#whatsapp-business)
4. [Lead Center Testing](#lead-center-testing)
5. [Voice Message Testing](#voice-message-testing)

---

## 🔵 Facebook Messenger Testing

### الخطوة 1: إعداد Facebook App

1. **إنشاء Facebook App**
   - اذهب إلى https://developers.facebook.com/
   - اضغط "Create App"
   - اختر "Business" أو "Consumer"
   - أدخل اسم التطبيق والبريد الإلكتروني

2. **إضافة Messenger Platform**
   - من Dashboard، اضغط "Add Product"
   - اختر "Messenger"
   - اضغط "Set Up"

3. **ربط Facebook Page**
   - في قسم "Access Tokens"
   - اختر صفحتك أو أنشئ صفحة جديدة
   - احفظ الـ Page Access Token

### الخطوة 2: إعداد Webhook

1. **في Facebook App Settings:**
   ```
   Callback URL: https://your-domain.com/webhook/facebook
   Verify Token: YOUR_SECRET_VERIFY_TOKEN
   ```

2. **في ملف .env:**
   ```env
   FACEBOOK_PAGE_ACCESS_TOKEN=your_page_access_token
   FACEBOOK_VERIFY_TOKEN=your_verify_token
   ```

3. **Webhook Subscriptions:**
   - ✅ messages
   - ✅ messaging_postbacks
   - ✅ messaging_optins
   - ✅ message_deliveries
   - ✅ message_reads

### الخطوة 3: الاختبار

#### اختبار الرسائل النصية

1. افتح صفحتك على Facebook
2. اضغط "Message" أو اذهب إلى m.me/your-page-name
3. أرسل رسائل تجريبية:
   ```
   - "مرحبا"
   - "عايز تيشيرت"
   - "بكام البنطلون؟"
   - "عندك جاكيتات؟"
   ```

#### اختبار الرسائل الصوتية

1. في Messenger، اضغط على أيقونة الميكروفون
2. سجل رسالة صوتية بالعربية
3. أرسلها
4. البوت سيرد بطلب كتابة الرسالة (إذا لم يكن Speech-to-Text مفعل)

#### التحقق من Lead Center

1. اذهب إلى صفحتك → Inbox
2. ابحث عن المحادثات
3. تأكد من تسجيل المحادثات بشكل صحيح

### اختبار متقدم

```bash
# اختبار Webhook يدوياً
curl -X POST https://your-domain.com/webhook/facebook \
  -H "Content-Type: application/json" \
  -d '{
    "entry": [{
      "messaging": [{
        "sender": {"id": "123456789"},
        "message": {"text": "عايز تيشيرت"}
      }]
    }]
  }'
```

---

## 📸 Instagram Direct Messages Testing

### الخطوة 1: إعداد Instagram Business Account

1. **تحويل الحساب إلى Business:**
   - Settings → Account → Switch to Professional Account
   - اختر "Business"

2. **ربط بـ Facebook Page:**
   - Settings → Account → Linked Accounts
   - اربط حساب Instagram بصفحة Facebook

### الخطوة 2: إعداد Instagram Messaging

1. **في Facebook App Dashboard:**
   - اذهب إلى "Instagram" → "Basic Display"
   - احصل على Instagram Access Token

2. **تفعيل Instagram Messaging API:**
   - Settings → Advanced Messaging
   - فعّل "Connected Tools"

### الخطوة 3: إعداد Webhook

```
Callback URL: https://your-domain.com/webhook/instagram
Verify Token: YOUR_SECRET_VERIFY_TOKEN
```

**Subscriptions:**
- ✅ messages
- ✅ messaging_postbacks
- ✅ message_reactions

### الخطوة 4: الاختبار

#### اختبار الرسائل المباشرة

1. افتح Instagram على الهاتف
2. اذهب إلى حساب Business الخاص بك
3. أرسل رسالة من حساب آخر:
   ```
   - "السلام عليكم"
   - "محتاج بنطلون جينز"
   - "عندكم مقاس L؟"
   ```

#### اختبار التعليقات (إن مدعوم)

1. انشر صورة منتج على Instagram
2. علّق على الصورة: "بكام؟"
3. تحقق من رد البوت في التعليقات

---

## 💚 WhatsApp Business Testing

### الخطوة 1: إعداد WhatsApp Business API

1. **التسجيل في WhatsApp Business Platform:**
   - https://business.whatsapp.com/
   - أو عبر Meta Business Suite

2. **الحصول على Phone Number ID:**
   - من WhatsApp Business Dashboard
   - احفظ Phone Number ID و Access Token

### الخطوة 2: إعداد Webhook

```
Callback URL: https://your-domain.com/webhook/whatsapp
Verify Token: YOUR_SECRET_VERIFY_TOKEN
```

في `.env`:
```env
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_ACCESS_TOKEN=your_access_token
```

### الخطوة 3: الاختبار

#### اختبار الرسائل النصية

1. احفظ رقم WhatsApp Business في جهازك
2. أرسل رسائل تجريبية:
   ```
   - "مرحبا"
   - "عايز أشوف المنتجات"
   - "كام سعر التيشيرت؟"
   ```

#### اختبار الرسائل الصوتية

1. سجل رسالة صوتية
2. أرسلها إلى رقم WhatsApp Business
3. البوت سيحاول تحويلها لنص (إذا مفعل) أو يطلب كتابة الرسالة

#### اختبار الصور

1. أرسل صورة (مثل: صورة منتج)
2. البوت سيرد بطلب توضيح

#### اختبار Templates (القوالب)

```python
# إرسال template message
from social_media_integration import WhatsAppIntegration

whatsapp = WhatsAppIntegration()
whatsapp.send_template_message(
    phone_number="+201234567890",
    template_name="greeting_message",
    language_code="ar"
)
```

---

## 📊 Lead Center Testing

### Facebook Lead Center

1. **الوصول إلى Lead Center:**
   - اذهب إلى Facebook Page
   - اضغط "Inbox" → "Lead Center"

2. **التحقق من المعلومات:**
   - ✅ اسم العميل
   - ✅ مصدر الرسالة (Messenger/Instagram/Comments)
   - ✅ حالة العميل (New/Contacted/Interested)
   - ✅ التصنيفات (Hot/Warm/Cold)

3. **تتبع النشاط:**
   - عدد الرسائل
   - آخر تفاعل
   - المنتجات المستفسر عنها

### استخدام API للحصول على Leads

```python
from lead_manager import LeadManager

lead_manager = LeadManager()

# الحصول على جميع Leads
leads = lead_manager.leads

# الحصول على إحصائيات
stats = lead_manager.get_statistics()
print(f"إجمالي Leads: {stats['total_leads']}")
print(f"Hot Leads: {stats['by_label'].get('hot', 0)}")
print(f"Converted: {stats['by_stage'].get('converted', 0)}")
```

### Lead Management API Testing

```bash
# الحصول على معلومات Lead
curl http://localhost:5000/leads/user123

# تحديث Lead
curl -X PUT http://localhost:5000/leads/user123 \
  -H "Content-Type: application/json" \
  -d '{
    "stage": "interested",
    "labels": ["hot", "vip"]
  }'

# الحصول على إحصائيات Leads
curl http://localhost:5000/leads/stats
```

---

## 🎤 Voice Message Testing

### إعداد Speech-to-Text

في `config.py`:
```python
CHATBOT_CONFIG = {
    'enable_voice_support': True,
}

FEATURES = {
    'voice_messages': True,
}
```

### اختبار محلي

```python
from speech_to_text import SpeechToTextHandler

handler = SpeechToTextHandler()

# اختبار ملف صوتي
result = handler.transcribe_audio_file('test_voice.wav', language='ar-EG')

if result['success']:
    print(f"النص: {result['text']}")
else:
    print(f"خطأ: {result['message']}")
```

### اختبار عبر WhatsApp

1. سجل رسالة صوتية بالعربية تقول: "عايز تيشيرت أزرق مقاس لارج"
2. أرسلها عبر WhatsApp
3. تحقق من رد البوت

### اختبار عبر Messenger

1. في محادثة Messenger، اضغط أيقونة الميكروفون
2. سجل رسالة: "بكام البنطلون الجينز؟"
3. أرسلها
4. انتظر رد البوت

---

## ✅ Checklist للاختبار الشامل

### Facebook Messenger
- [ ] تسجيل الدخول وإعداد App
- [ ] ربط Webhook
- [ ] اختبار رسائل نصية بالعربية
- [ ] اختبار رسائل بالعامية المصرية
- [ ] اختبار رسائل صوتية
- [ ] اختبار الصور
- [ ] التحقق من Lead Center
- [ ] اختبار البحث عن منتجات
- [ ] اختبار الأسعار
- [ ] اختبار التوصيات

### Instagram
- [ ] تحويل الحساب لـ Business
- [ ] ربط بصفحة Facebook
- [ ] إعداد Webhook
- [ ] اختبار الرسائل المباشرة
- [ ] اختبار التعليقات (إن أمكن)
- [ ] التحقق من Lead Center

### WhatsApp
- [ ] التسجيل في WhatsApp Business API
- [ ] إعداد Webhook
- [ ] اختبار رسائل نصية
- [ ] اختبار رسائل صوتية
- [ ] اختبار الصور
- [ ] اختبار القوالب (Templates)
- [ ] اختبار الردود التلقائية

### Lead Management
- [ ] تتبع العملاء الجدد
- [ ] تصنيف العملاء (Hot/Warm/Cold)
- [ ] تحديث مراحل العملاء
- [ ] عرض الإحصائيات
- [ ] تصدير البيانات

---

## 🐛 استكشاف الأخطاء الشائعة

### مشكلة: Webhook لا يتلقى الرسائل

**الحل:**
1. تأكد من أن الـ Webhook URL صحيح وقابل للوصول
2. تحقق من Verify Token
3. راجع logs السيرفر: `tail -f logs/chatbot.log`
4. استخدم أدوات مثل ngrok للاختبار المحلي

### مشكلة: البوت لا يرد

**الحل:**
1. تحقق من أن السيرفر يعمل: `curl http://localhost:5000/`
2. راجع الـ logs
3. تأكد من صحة Access Tokens
4. جرب إرسال طلب يدوي عبر curl

### مشكلة: الرسائل الصوتية لا تعمل

**الحل:**
1. تأكد من تثبيت `SpeechRecognition`: `pip install SpeechRecognition`
2. تحقق من `enable_voice_support` في config.py
3. للإنتاج، استخدم Google Speech-to-Text API بدلاً من المكتبة المحلية

---

## 📝 Template لتقرير الاختبار

```markdown
# Test Report - تقرير الاختبار

التاريخ: [DATE]
المختبر: [NAME]

## Facebook Messenger
- ✅ / ❌ إعداد Webhook
- ✅ / ❌ الرسائل النصية
- ✅ / ❌ الرسائل الصوتية
- ملاحظات: [...]

## Instagram
- ✅ / ❌ الرسائل المباشرة
- ✅ / ❌ التعليقات
- ملاحظات: [...]

## WhatsApp
- ✅ / ❌ الرسائل النصية
- ✅ / ❌ الرسائل الصوتية
- ملاحظات: [...]

## Lead Center
- ✅ / ❌ تتبع Leads
- ✅ / ❌ الإحصائيات
- ملاحظات: [...]

## الخلاصة
[ملخص عام للاختبار]
```

---

**للمزيد من المساعدة:**
- [Facebook Messenger Platform Docs](https://developers.facebook.com/docs/messenger-platform)
- [Instagram Messaging API Docs](https://developers.facebook.com/docs/instagram-api)
- [WhatsApp Business API Docs](https://developers.facebook.com/docs/whatsapp)
