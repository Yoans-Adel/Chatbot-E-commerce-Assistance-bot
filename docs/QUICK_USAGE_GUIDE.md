# 🎯 BWW Store Chatbot - Quick Usage Guide

## 🚀 Quick Start Commands

### 1. Sync Products from API
```bash
# Sync products from BWW API
python sync_products.py

# Output: 10 products fetched, transformed, and saved to data/products.json
```

### 2. Test Intent Detection
```bash
# Test Egyptian Arabic intent recognition
python -c "from egyptian_intent_handler import intent_handler; print(intent_handler.detect_intent('عايز تيشيرت أزرق'))"
```

### 3. Send WhatsApp Message
```python
from whatsapp_handler import whatsapp_handler

# Send test message
whatsapp_handler.send_text_message(
    "201234567890",  # Replace with actual number
    "مرحباً من BWW Store! 🛍️"
)
```

### 4. Launch Chatbot
```bash
python gradio_app.py
# Opens at: http://localhost:7861
```

---

## 💬 Testing New Intents

### Product Search (البحث عن المنتجات)
```
User: "عايز تيشيرت أزرق مقاس L"
Intent: product_search
Entities: {product_type: "تيشيرت", colors: ["أزرق"], size: "L"}

User: "عندكم بنطلون جينز رجالي؟"
Intent: product_search
Entities: {product_type: "بنطلون", material: "جينز", category: "Men's Fashion"}
```

### Discount Inquiry (الاستفسار عن العروض)
```
User: "عندكم عروض او تخفيضات؟"
Intent: discount_inquiry

User: "فيه كوبون خصم؟"
Intent: discount_inquiry

User: "كود الخصم ايه؟"
Intent: discount_inquiry
```

### Order Tracking (تتبع الطلب)
```
User: "فين طلبي؟"
Intent: order_status

User: "عايز اتتبع الشحنة"
Intent: order_status

User: "الطلب وصل فين؟"
Intent: order_status
```

### Product Comparison (مقارنة المنتجات)
```
User: "ايه الفرق بين المنتجين دول؟"
Intent: comparison

User: "انهي احسن؟"
Intent: comparison

User: "قارنلي بين التيشيرتين"
Intent: comparison
```

### Recommendations (التوصيات)
```
User: "رشحلي تيشيرت حلو"
Intent: recommendation

User: "ايه احسن منتج عندكم؟"
Intent: recommendation

User: "عايز حاجة شبه دي"
Intent: recommendation
```

### Size Inquiry (الاستفسار عن المقاس)
```
User: "جدول المقاسات ايه؟"
Intent: size_inquiry

User: "مقاس M هيظبط معايا؟"
Intent: size_inquiry

User: "عايز اعرف مقاس مناسب"
Intent: size_inquiry
```

### Cart/Checkout (السلة والدفع)
```
User: "حط في العربية"
Intent: cart_action

User: "عايز أشوف السلة"
Intent: cart_action

User: "خلص الطلب"
Intent: cart_action
```

### Contact Support (خدمة العملاء)
```
User: "عايز اتواصل معاكم"
Intent: contact_inquiry

User: "رقم خدمة العملاء ايه؟"
Intent: contact_inquiry

User: "فين فرعكم؟"
Intent: contact_inquiry
```

### Reviews (التقييمات)
```
User: "ايه تقييم المنتج ده؟"
Intent: review_inquiry

User: "حد جرب المنتج ده؟"
Intent: review_inquiry

User: "عايز اشوف الآراء"
Intent: review_inquiry
```

---

## 📱 WhatsApp Integration Examples

### Order Confirmation
```python
from whatsapp_handler import whatsapp_handler

result = whatsapp_handler.send_order_confirmation(
    to="201234567890",
    order_id="ORD-2024-12345",
    total=1250.50,
    items_count=3
)

print(result)
# Output: {'success': True, 'data': {...}}
```

### Tracking Update
```python
result = whatsapp_handler.send_tracking_update(
    to="201234567890",
    order_id="ORD-2024-12345",
    tracking_number="BWW-98765",
    status="shipped"  # or: processing, out_for_delivery, delivered
)
```

### Product Recommendations
```python
products = [
    {
        "name": "تيشيرت قطن رجالي",
        "price": 299,
        "url": "https://bww-store.com/products/123"
    },
    {
        "name": "بنطلون جينز",
        "price": 450,
        "url": "https://bww-store.com/products/456"
    }
]

result = whatsapp_handler.send_product_recommendation(
    to="201234567890",
    customer_name="أحمد",
    products=products
)
```

---

## 🔄 Product Sync Usage

### Basic Sync
```python
from sync_products import ProductSyncManager

sync_manager = ProductSyncManager()

# Sync all products
stats = sync_manager.sync_products()

print(f"Fetched: {stats['fetched']}")
print(f"Saved: {stats['saved']}")
print(f"Errors: {stats['errors']}")
```

### Search Products
```python
# Search by query
products = sync_manager.search_products(
    query="تيشيرت",
    max_results=10
)

# Search by category
products = sync_manager.search_products(
    query="",
    category="أزياء رجالي",
    max_results=20
)
```

### Get Product by ID
```python
product = sync_manager.get_product_by_id("188")

if product:
    print(f"Name: {product['name']}")
    print(f"Price: {product['price']} EGP")
    print(f"Stock: {product['stock_quantity']}")
    print(f"Category: {product['category']}")
```

---

## 🧪 Testing FAQ Responses

```python
from egyptian_intent_handler import intent_handler

# Test shipping FAQ
result = intent_handler.detect_intent("التوصيل بياخد قد ايه؟")
print(result['intent'])  # faq
print(result['faq_type'])  # shipping

response = intent_handler.get_faq_response('shipping')
print(response)

# Test return policy
result = intent_handler.detect_intent("ممكن أرجع المنتج؟")
print(result['faq_type'])  # return

# Test payment methods
result = intent_handler.detect_intent("طرق الدفع ايه؟")
print(result['faq_type'])  # payment

# Test size guide
result = intent_handler.detect_intent("جدول المقاسات")
print(result['faq_type'])  # sizes

# Test warranty
result = intent_handler.detect_intent("فيه ضمان؟")
print(result['faq_type'])  # warranty

# Test contact
result = intent_handler.detect_intent("عايز اتصل بيكم")
print(result['faq_type'])  # contact
```

---

## 📊 Entity Extraction Examples

```python
from egyptian_intent_handler import intent_handler

# Extract multiple entities
result = intent_handler.detect_intent("عايز تيشيرت أزرق قطن مقاس L رجالي")

entities = result['entities']
print(f"Product: {entities.get('product_type')}")        # تيشيرت
print(f"Color: {entities.get('colors')}")                # ['أزرق']
print(f"Material: {entities.get('material')}")           # قطن
print(f"Size: {entities.get('size')}")                   # L
print(f"Category: {entities.get('category')}")           # Men's Fashion
```

---

## 🎨 Supported Entities

### Categories (الفئات)
- رجالي / Men's Fashion
- حريمي / Women's Fashion
- أطفال / Kids' Fashion
- اكسسوارات / Accessories
- أحذية / Shoes

### Product Types (أنواع المنتجات)
- تيشيرت, بنطلون, فستان, جاكيت, حذاء, بيجاما
- قميص, شورت, جوارب, حزام, شنطة

### Colors (الألوان)
- أبيض, أسود, أحمر, أزرق, أخضر, أصفر, رمادي
- بني, بينك, برتقالي, بنفسجي, تركواز, كريمي

### Materials (الخامات)
- قطن, بوليستر, حرير, جينز, صوف, كتان, جلد, شمواه

### Sizes (المقاسات)
- S, M, L, XL, XXL, 2XL, 3XL

---

## 🔧 Configuration

### BWW API Settings
```python
# In bww_api_client.py
API_URL = "https://api-v1.bww-store.com/api/v1/"
SECRET_KEY = "BwwSecretKey2025"
# Authentication: SHA256(SECRET_KEY + UTC_datetime)
```

### WhatsApp Settings
```python
# In whatsapp_handler.py
PHONE_NUMBER_ID = "767028226502871"
ACCESS_TOKEN = "EAASnfjXSEE4BPkM8amSO8vlO6TpcbA7..."
API_VERSION = "v18.0"
VERIFY_TOKEN = "bww_webhook_token"
```

### Product Sync Settings
```python
# In sync_products.py
PRODUCTS_FILE = "data/products.json"
MAX_PAGES = 15  # 15 pages × 10 products = 150 products max
BACKUP_ON_SYNC = True  # Create backup before sync
```

---

## 🐛 Troubleshooting

### API Authentication Issues
```bash
# Check if UTC time is correct
python -c "from datetime import datetime; print(datetime.utcnow())"

# Test API directly
python test_api_structure.py
```

### Intent Not Detected
```python
# Check confidence score
result = intent_handler.detect_intent("your message")
print(f"Intent: {result['intent']}")
print(f"Confidence: {result['confidence']}")
print(f"Entities: {result['entities']}")
```

### WhatsApp Not Sending
```python
# Test with detailed error
result = whatsapp_handler.send_text_message("201234567890", "test")
if not result['success']:
    print(f"Error: {result['error']}")
```

### Product Sync Failing
```bash
# Check logs
cat logs/chatbot.log

# Run with verbose output
python sync_products.py 2>&1 | tee sync_output.log
```

---

## 📚 More Documentation

- **Complete Guide:** `docs/COMPLETE_GUIDE.md`
- **API Documentation:** `API_DOCUMENTATION.md`
- **Deployment Guide:** `DEPLOYMENT_GUIDE.md`
- **Arabic Guide:** `PROJECT_COMPLETE_ARABIC.md`
- **Enhancements Summary:** `docs/ENHANCEMENTS_COMPLETE.md`

---

**Last Updated:** October 12, 2025  
**Status:** ✅ All Features Working  
**Ready for Production:** Yes
