# 🎯 نظام إدارة العملاء المحتملين - الدليل الشامل
# Lead Management System - Complete Guide

> **آخر تحديث**: October 12, 2025  
> **الإصدار**: 2.0 (Consolidated)  
> **الحالة**: ✅ Production Ready

---

## 📚 جدول المحتويات | Table of Contents

1. [نظرة عامة](#overview)
2. [الأنظمة الأربعة](#four-systems)
3. [المراحل والتسميات](#stages-labels)
4. [أنواع العملاء السبعة](#seven-types)
5. [نظام جمع الطلبات](#order-collection)
6. [تكامل Facebook](#facebook-integration)
7. [الاستخدام والتكامل](#usage-integration)
8. [الاختبار](#testing)
9. [الأسئلة الشائعة](#faq)

---

## 🎯 نظرة عامة | Overview {#overview}

نظام متكامل لإدارة العملاء المحتملين مع:
- ✅ **4 مراحل** (Intake → Qualified → In-Progress → Converted)
- ✅ **4 تسميات أساسية** (جملة، قطاعي، عميل جديد، المحافظة)
- ✅ **7 أنواع عملاء** مع تصنيف تلقائي ذكي
- ✅ **جمع بيانات تفاعلي** مع رسائل عربية مخصصة
- ✅ **مزامنة Facebook** تلقائية كاملة

### الملفات الأربعة الأساسية:
```
📦 Lead Management System/
├── lead_manager.py                    # إدارة المراحل والتسميات
├── lead_classification_system.py     # تصنيف العملاء (7 أنواع)
├── order_collection_system.py        # جمع بيانات الطلبات
└── facebook_leads_integration.py     # مزامنة Facebook
```

---

## 🔧 الأنظمة الأربعة | Four Systems {#four-systems}

### 1️⃣ Lead Manager (المدير الرئيسي)
**الملف**: `lead_manager.py`

```python
from lead_manager import lead_manager, LeadStage, LeadLabel

# إنشاء عميل جديد
lead = lead_manager.create_lead(
    user_id="fb_12345",
    name="أحمد محمد",
    platform="facebook",
    phone="01234567890"
)

# تحديث المرحلة
lead_manager.update_lead_stage(
    user_id="fb_12345",
    new_stage=LeadStage.QUALIFIED,
    reason="Customer showed interest"
)

# إضافة تسمية
lead_manager.add_label("fb_12345", LeadLabel.RETAIL)

# إحصائيات
stats = lead_manager.get_statistics()
print(f"Total leads: {stats['total_leads']}")
print(f"Conversion rate: {stats['conversion_rate']}%")
```

**الميزات**:
- ✅ إدارة المراحل الأربعة
- ✅ إدارة التسميات (11 تسمية)
- ✅ سجل كامل للمحادثات والطلبات
- ✅ إحصائيات شاملة
- ✅ مزامنة تلقائية مع Facebook

---

### 2️⃣ Customer Classifier (مصنف العملاء)
**الملف**: `lead_classification_system.py`

```python
from lead_classification_system import customer_classifier

# تصنيف عميل من محادثاته
conversation_history = [
    {'sender': 'user', 'message': 'عندكم حاجة مميزة ونادرة؟'},
    {'sender': 'bot', 'message': 'أيوه عندنا قطع محدودة'},
    {'sender': 'user', 'message': 'عايز حاجة مش عند حد تاني'}
]

customer_type, confidence = customer_classifier.classify_customer(
    conversation_history
)
# Result: ('scarcity_buyer', 0.85)

# رسالة مخصصة
message = customer_classifier.generate_personalized_message(
    customer_type='scarcity_buyer',
    context='greeting'
)
print(message)  # رسالة ترحيب مخصصة لعميل الندرة
```

**الأنواع السبعة**:
1. **scarcity_buyer** - عميل الندرة (يبحث عن القطع النادرة)
2. **emotional_buyer** - عميل العاطفة (يشتري بالعاطفة)
3. **value_seeker** - عميل القيمة (خايف من فوات الفرصة)
4. **loyal_buyer** - عميل الولاء (عميل متكرر)
5. **logical_buyer** - عميل المنطق (يحتاج تفاصيل)
6. **bargain_hunter** - عميل التوفير (يرد على العروض فقط)
7. **hesitant_buyer** - عميل التردد (يؤكد ثم يلغي)

---

### 3️⃣ Order Collector (جامع الطلبات)
**الملف**: `order_collection_system.py`

```python
from order_collection_system import order_collector

# بدء جمع بيانات الطلب
cart_items = [
    {"name": "تيشيرت قطن", "price": 299, "quantity": 2}
]

result = order_collector.start_order_collection(cart_items, 'retail')
print(result['message'])  # رسالة طلب البيانات

# معالجة الإدخالات
order_data = result['order_data']

# الاسم
success, msg, next_field = order_collector.process_field_input(
    order_data, 'name', 'أحمد محمد'
)

# العنوان
success, msg, next_field = order_collector.process_field_input(
    order_data, 'address', '5 شارع النيل، مدينة نصر'
)

# المحافظة
success, msg, next_field = order_collector.process_field_input(
    order_data, 'governorate', 'القاهرة'
)

# الهاتف
success, msg, next_field = order_collector.process_field_input(
    order_data, 'phone', '01234567890'
)
# رسالة التأكيد النهائية تظهر تلقائياً
```

**الميزات**:
- ✅ جمع تفاعلي (الاسم، العنوان، المحافظة، الهاتف)
- ✅ التحقق التلقائي من البيانات
- ✅ رسائل عربية مخصصة
- ✅ دعم 27 محافظة مصرية
- ✅ شحن موحد 70 جنيه
- ✅ تحويل عملاء الجملة لـ WhatsApp

---

### 4️⃣ Facebook Integration (تكامل فيسبوك)
**الملف**: `facebook_leads_integration.py`

```python
from facebook_leads_integration import fb_leads

# الإعدادات (في .env)
# FB_PAGE_ACCESS_TOKEN=your_token
# FB_PAGE_ID=your_page_id

# مزامنة عميل
lead_data = lead_manager.get_lead("fb_12345")
success = fb_leads.sync_lead_data(lead_data)

# تحديث مرحلة في Facebook
fb_leads.update_lead_stage(
    fb_lead_id="fb_lead_123",
    stage="qualified",
    reason="Customer placed order"
)

# إضافة ملاحظة
fb_leads.add_note(
    fb_lead_id="fb_lead_123",
    note="العميل أبدى اهتمام بمنتجات الملابس الحريمي"
)
```

**الميزات**:
- ✅ إنشاء عملاء تلقائياً
- ✅ مزامنة المراحل والتسميات
- ✅ معالجة Webhooks
- ✅ تحديثات ثنائية الاتجاه

---

## 📊 المراحل والتسميات | Stages & Labels {#stages-labels}

### المراحل الأربعة | Four Stages

```python
LEAD_STAGES = {
    'intake': {
        'name_ar': 'Intake',
        'description': 'عميل محتمل جديد - أول تواصل',
        'order': 1
    },
    'qualified': {
        'name_ar': 'Qualified',
        'description': 'عميل مؤهل - أبدى اهتمام حقيقي',
        'order': 2
    },
    'in_progress': {
        'name_ar': 'In-Progress',
        'description': 'جاري المتابعة - في طور إتمام الصفقة',
        'order': 3
    },
    'converted': {
        'name_ar': 'Converted',
        'description': 'تم التحويل - أتم عملية شراء',
        'order': 4
    }
}
```

### التسميات الأساسية | Base Labels

```python
LEAD_LABELS = {
    'wholesale': {
        'name_ar': 'جملة',
        'color': '#FF6B6B',
        'priority': 'high',
        'action': 'redirect_to_whatsapp'
    },
    'retail': {
        'name_ar': 'قطاعي',
        'color': '#4ECDC4',
        'priority': 'normal',
        'action': 'process_order'
    },
    'new_customer': {
        'name_ar': 'New Customer',
        'color': '#95E1D3',
        'priority': 'medium',
        'auto_assign': True
    },
    'governorate': {
        'name_ar': 'المحافظة',
        'color': '#F38181',
        'priority': 'low'
    }
}
```

---

## 👥 أنواع العملاء السبعة | Seven Customer Types {#seven-types}

### 1. عميل الندرة | Scarcity Buyer
```python
{
    'keywords': r'نادر|مميز|قطعة واحدة|حصري|محدود|خارجي',
    'behaviors': ['quick_decisions', 'seeks_unique_items'],
    'focus': 'ملابس حريمي خارجي',
    'strategy': 'أبرز القطع المحدودة والنادرة'
}
```

### 2. عميل العاطفة | Emotional Buyer
```python
{
    'keywords': r'حلو|جميل|حبيته|عاجبني|يجنن|رائع',
    'behaviors': ['emotion_driven', 'impulsive'],
    'strategy': 'استخدم لغة عاطفية ووصف جذاب'
}
```

### 3. عميل القيمة | Value Seeker
```python
{
    'keywords': r'سعر كويس|صفقة|مايضيعش|خايف أندم|فرصة',
    'behaviors': ['fear_of_missing_out', 'quick_decisions'],
    'strategy': 'أكد على القيمة المضافة والعروض المحدودة'
}
```

### 4. عميل الولاء | Loyal Buyer
```python
{
    'keywords': r'اشتريت قبل كده|عميل قديم|اخدت منكم|دايماً',
    'behaviors': ['repeat_customer', 'trusts_brand'],
    'strategy': 'عروض حصرية وبرامج ولاء'
}
```

### 5. عميل المنطق | Logical Buyer
```python
{
    'keywords': r'مواصفات|تفاصيل|خامة|مقاس|قياس|معلومات',
    'behaviors': ['detail_oriented', 'slow_decisions'],
    'strategy': 'قدم معلومات دقيقة ومفصلة'
}
```

### 6. عميل التوفير | Bargain Hunter
```python
{
    'keywords': r'عرض|خصم|199|99|تخفيض|deal|offer',
    'behaviors': ['price_sensitive', 'waits_for_deals'],
    'strategy': 'ركز على العروض والأسعار المخفضة'
}
```

### 7. عميل التردد | Hesitant Buyer
```python
{
    'keywords': r'مش متأكد|محتار|كنسل|ألغي|لسه بفكر',
    'behaviors': ['changes_mind', 'needs_reassurance'],
    'strategy': 'طمأنة مستمرة وضمانات واضحة'
}
```

---

## 📦 نظام جمع الطلبات | Order Collection System {#order-collection}

### الرسالة الأساسية (كما طلبت الشركة)
```
علشان نأكد الأوردر ونجهزه للشحن 🚚، محتاجين من حضرتك تبعتلنا البيانات دي:

الاسم  ✍
العنوان بالتفصيل 🏠
المحافظة 📍
رقم التليفون 📞

بعد استلام البيانات هنأكدلك الأوردر ونشحنه على طول ✅

بناكد علي حضرتك مره اخري

✅ مميزات الشراء أونلاين من خلالنا:
• دفع عند الاستلام 💵
• متاح المعاينة قبل الاستلام 👀
• الشحن موحد 70 جنيه لجميع المحافظات 📦
```

### المحافظات المتاحة (27 محافظة)
```python
available_governorates = [
    'القاهرة', 'الجيزة', 'الإسكندرية', 'الشرقية', 'المنوفية',
    'القليوبية', 'البحيرة', 'الدقهلية', 'الغربية', 'كفر الشيخ',
    'دمياط', 'بورسعيد', 'الإسماعيلية', 'السويس', 'شمال سيناء',
    'جنوب سيناء', 'مطروح', 'الفيوم', 'بني سويف', 'المنيا',
    'أسيوط', 'سوهاج', 'قنا', 'الأقصر', 'أسوان', 'البحر الأحمر',
    'الوادي الجديد'
]
```

### التحقق من الهاتف
```python
# أنماط الأرقام المصرية المقبولة
patterns = [
    r'^(002)?01[0125][0-9]{8}$',  # مع/بدون كود الدولة
    r'^(\+2)?01[0125][0-9]{8}$'
]
```

---

## 🔗 تكامل Facebook | Facebook Integration {#facebook-integration}

### الإعدادات المطلوبة

**ملف `.env`:**
```bash
# Facebook Lead Center
FB_PAGE_ACCESS_TOKEN=EAAxxxxxxxxxxxxxxx
FB_PAGE_ID=1234567890

# تخزين البيانات
LEADS_FILE=leads.json
```

### الحصول على Access Token

1. اذهب إلى: https://developers.facebook.com/tools/accesstoken/
2. اختر صفحتك
3. انسخ الـ Page Access Token
4. أضفه في `.env`

### مزامنة تلقائية

```python
# المزامنة تحدث تلقائياً عند:
# 1. إنشاء عميل جديد
# 2. تحديث المرحلة
# 3. إضافة تسمية
# 4. إضافة طلب
# 5. تصنيف العميل

# لتفعيل المزامنة اليدوية:
from facebook_leads_integration import fb_leads

lead_data = lead_manager.get_lead(user_id)
fb_leads.sync_lead_data(lead_data)
```

---

## 🚀 الاستخدام والتكامل | Usage & Integration {#usage-integration}

### السيناريو الكامل

```python
# ============================================
# السيناريو: عميل جديد يريد الشراء
# ============================================

from lead_manager import lead_manager, LeadStage, LeadLabel
from lead_classification_system import customer_classifier
from order_collection_system import order_collector

# 1. عميل جديد
user_id = "fb_12345"
lead = lead_manager.create_lead(
    user_id=user_id,
    name="أحمد محمد",
    platform="facebook",
    phone="01234567890"
)
# ✅ Stage: intake
# ✅ Label: new_customer

# 2. محادثات
conversations = [
    "مرحبا، عندكم تيشيرتات؟",
    "عايز حاجة مميزة ونادرة",
    "حلوين أوي، عايز أطلب"
]

for msg in conversations:
    lead_manager.add_conversation(user_id, msg, sender='user')
    # يتم التصنيف تلقائياً بعد 3 محادثات

# 3. التصنيف
customer_type, confidence = lead_manager.classify_and_update(user_id)
print(f"نوع العميل: {customer_type} ({confidence:.0%})")
# Result: scarcity_buyer (85%)

# 4. بدء الطلب
cart = [
    {"name": "تيشيرت قطن", "price": 299, "quantity": 2},
    {"name": "بنطلون جينز", "price": 450, "quantity": 1}
]

result = order_collector.start_order_collection(cart, 'retail')
order_data = result['order_data']
# ✅ رسالة طلب البيانات تُرسل

# 5. جمع البيانات
fields = [
    ('name', 'أحمد محمد علي'),
    ('address', '5 شارع النيل، مدينة نصر، عمارة 10'),
    ('governorate', 'القاهرة'),
    ('phone', '01234567890')
]

for field, value in fields:
    success, message, next_field = order_collector.process_field_input(
        order_data, field, value
    )
    print(message)

# 6. حفظ الطلب
lead_manager.add_order(user_id, order_data)
# ✅ Stage: intake → qualified → in_progress

# 7. التحقق
updated_lead = lead_manager.get_lead(user_id)
print(f"""
المرحلة: {updated_lead['stage']}
التسميات: {updated_lead['labels']}
عدد الطلبات: {len(updated_lead['orders'])}
""")

# 8. المزامنة مع Facebook
# ✅ تتم تلقائياً في الخلفية
```

### الربط مع chatbot_engine.py

```python
# في chatbot_engine.py

from lead_manager import lead_manager
from lead_classification_system import customer_classifier
from order_collection_system import order_collector

# State management
conversation_states = {}

def process_message(user_id, message, platform='facebook'):
    """معالجة الرسالة الرئيسية"""
    
    # 1. إنشاء/جلب العميل
    if not lead_manager.get_lead(user_id):
        lead_manager.create_lead(
            user_id=user_id,
            platform=platform
        )
    
    # 2. تسجيل المحادثة
    lead_manager.add_conversation(user_id, message, sender='user')
    
    # 3. التحقق من حالة جمع البيانات
    state = conversation_states.get(user_id, 'normal')
    
    if state.startswith('collecting_'):
        # في حالة جمع بيانات الطلب
        response = handle_order_data_collection(user_id, message)
    else:
        # محادثة عادية
        intent = detect_intent(message)
        
        if intent == 'order':
            response = start_order_process(user_id)
            conversation_states[user_id] = 'collecting_name'
        else:
            response = handle_normal_conversation(user_id, message, intent)
    
    # 4. تسجيل رد البوت
    lead_manager.add_conversation(user_id, response, sender='bot')
    
    return response
```

---

## 🧪 الاختبار | Testing {#testing}

### تشغيل الاختبار الشامل

```bash
python test_lead_management_system.py
```

### الاختبارات المتاحة

```python
# 1. اختبار التصنيف
def test_lead_classification():
    conversation = [
        {'sender': 'user', 'message': 'عندكم حاجة نادرة؟'},
        {'sender': 'bot', 'message': 'أيوه عندنا قطع محدودة'},
        {'sender': 'user', 'message': 'عايز حاجة مميزة'}
    ]
    customer_type, confidence = customer_classifier.classify_customer(conversation)
    assert customer_type == 'scarcity_buyer'
    assert confidence > 0.7

# 2. اختبار إدارة العملاء
def test_lead_manager():
    lead = lead_manager.create_lead("test_123", name="Test User")
    assert lead['stage'] == 'intake'
    assert 'new_customer' in lead['labels']
    
    lead_manager.update_lead_stage("test_123", 'qualified')
    updated = lead_manager.get_lead("test_123")
    assert updated['stage'] == 'qualified'

# 3. اختبار جمع الطلبات
def test_order_collection():
    cart = [{"name": "Product", "price": 100, "quantity": 1}]
    result = order_collector.start_order_collection(cart, 'retail')
    assert result['status'] == 'collecting_data'
    
    order_data = result['order_data']
    success, msg, next = order_collector.process_field_input(
        order_data, 'name', 'Test Name'
    )
    assert success == True
    assert next == 'address'

# 4. اختبار Facebook (يحتاج credentials)
def test_facebook_integration():
    # تأكد من وجود FB_PAGE_ACCESS_TOKEN
    assert fb_leads.access_token is not None
```

---

## ❓ الأسئلة الشائعة | FAQ {#faq}

### Q1: كيف أبدأ استخدام النظام؟
```bash
# 1. اختبر النظام
python test_lead_management_system.py

# 2. راجع الأمثلة في هذا الملف
# 3. أضف الإعدادات في .env
# 4. اربط مع chatbot_engine.py
```

### Q2: كيف أعرف نوع العميل؟
```python
lead = lead_manager.get_lead(user_id)
customer_type = lead.get('customer_type')
confidence = lead.get('customer_confidence')

if customer_type:
    print(f"النوع: {customer_type}")
    print(f"الثقة: {confidence:.0%}")
else:
    print("يحتاج 3 محادثات على الأقل للتصنيف")
```

### Q3: كيف أغير رسالة جمع البيانات؟
```python
# في order_collection_system.py، عدّل:
self.confirmation_template = """
رسالتك الجديدة هنا...
"""
```

### Q4: كيف أضيف محافظة جديدة؟
```python
# في order_collection_system.py، أضف في:
self.available_governorates = [
    # ... المحافظات الموجودة
    'محافظة جديدة'
]
```

### Q5: كيف أختبر بدون Facebook؟
```python
# النظام يعمل بدون Facebook
# المزامنة تحدث فقط إذا كانت credentials موجودة

# للتعطيل المؤقت:
# لا تضع FB_PAGE_ACCESS_TOKEN في .env
```

---

## 📊 الإحصائيات | Statistics

### الحصول على إحصائيات شاملة

```python
stats = lead_manager.get_statistics()

# البيانات المتاحة:
{
    'total_leads': 150,
    'by_stage': {
        'intake': 45,
        'qualified': 60,
        'in_progress': 30,
        'converted': 15
    },
    'by_label': {
        'retail': 120,
        'wholesale': 30
    },
    'by_customer_type': {
        'value_seeker': 40,
        'logical_buyer': 35,
        'bargain_hunter': 25
    },
    'conversion_rate': 10.0,           # %
    'avg_interactions': 5.2,
    'avg_orders_per_lead': 1.2,
    'total_orders': 180,
    'total_revenue': 54000.0,
    'avg_revenue_per_lead': 360.0
}
```

### ملخص عميل واحد

```python
summary = lead_manager.get_lead_summary(user_id)
print(summary)

# النتيجة:
"""
📊 ملخص العميل المحتمل

👤 معلومات أساسية:
• المعرّف: fb_12345
• الاسم: أحمد محمد
• الهاتف: 01234567890
• المنصة: facebook

📍 المرحلة الحالية:
• Qualified
• عميل مؤهل - أبدى اهتمام حقيقي

🏷️ التسميات:
retail, new_customer

🎯 نوع العميل:
• عميل الندرة
• الثقة: 85%
• يبحث عن القطع النادرة والمميزة

💬 التفاعل:
• عدد المحادثات: 5
• آخر محادثة: 3 رسائل

🛍️ الطلبات:
• عدد الطلبات: 1
• آخر طلب: ORD-20251012123456
• القيمة: 1068 جنيه
"""
```

---

## ✅ Checklist الإطلاق

### قبل الإطلاق
- [ ] اختبار جميع الأنظمة (`test_lead_management_system.py`)
- [ ] إعداد Facebook credentials في `.env`
- [ ] ربط مع `chatbot_engine.py`
- [ ] اختبار مع 5-10 عملاء تجريبيين
- [ ] مراجعة الرسائل العربية
- [ ] التأكد من المحافظات المتاحة
- [ ] اختبار التحقق من الهاتف

### بعد الإطلاق
- [ ] متابعة الإحصائيات يومياً
- [ ] مراجعة تصنيفات العملاء
- [ ] تحسين أنماط الكلمات المفتاحية
- [ ] جمع feedback من العملاء
- [ ] تحديث الرسائل حسب الحاجة

---

## 🎯 الخلاصة

نظام متكامل **جاهز للإنتاج** يوفر:

✅ **4 مراحل** للعملاء المحتملين  
✅ **7 أنواع** تصنيف ذكي  
✅ **11 تسمية** للتنظيم  
✅ **رسائل عربية** مخصصة  
✅ **جمع بيانات** تلقائي  
✅ **مزامنة Facebook** كاملة  
✅ **إحصائيات شاملة**  

**الحالة**: ✅ مكتمل وجاهز للاستخدام  
**آخر تحديث**: October 12, 2025  
**الإصدار**: 2.0

---

**📞 للدعم**: راجع أمثلة الاستخدام أعلاه أو شغّل `test_lead_management_system.py`
