# 📚 Resources - E-commerce Chatbot

## 🎯 Overview

This resources guide provides essential information for developers, operators, and users of the E-commerce Chatbot, including API documentation, testing resources, and deployment assets.

---

## 📋 Table of Contents

1. Hugging Face Space
2. API Documentation
3. Testing Resources
4. Development Resources
5. Deployment Assets

---

## 🏠 Hugging Face Space

### Space Configuration

```yaml
---
title: E-commerce Chatbot Egypt
emoji: 🛍️
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 5.31.0
app_file: gradio_app.py
pinned: false
license: mit
tags:
  - chatbot
  - ecommerce
  - arabic
  - egyptian
  - nlp
  - retail
---
```

### Live Demo

**🌐 Access the live chatbot:** [Hugging Face Spaces](https://huggingface.co/spaces/YOUR_USERNAME/ecommerce-chatbot-egypt)

### Features Overview

- ✅ **Egyptian Dialect Support** - Full support for Egyptian colloquial Arabic
- ✅ **Smart Product Search** - Intelligent product search capabilities
- ✅ **Price & Availability** - Real-time pricing and stock information
- ✅ **Product Recommendations** - AI-powered product suggestions
- ✅ **FAQ System** - Automated frequently asked questions
- ✅ **Order Tracking** - Complete order status tracking
- ✅ **Lead Management** - Customer relationship management
- ✅ **Multi-platform Integration** - Facebook, Instagram, WhatsApp integration

### How to Use

1. Type your message in Egyptian dialect in the text box
2. Press "Send" or Enter
3. The bot will respond and help you choose the right product

#### Example Conversations

Try these Egyptian dialect phrases:
- `عايز تيشيرت قطن` - "I want a cotton t-shirt"
- `بكام البنطلون الجينز؟` - "How much are the jeans?"
- `عندك جاكيتات كبيرة؟` - "Do you have large jackets?"
- `وريني البناطيل` - "Show me the pants"
- `عايز أطلب` - "I want to order"
- `إيه أنواع الشحن؟` - "What shipping options?"
- `محتاج مساعدة` - "I need help"

---

## 🔌 API Documentation

### Base URL
```
http://localhost:5000
```

### External API Integration

This chatbot supports integration with external product APIs. The `product_api.py` module provides a flexible client that supports:

#### Authentication Methods:
- **Bearer Token**: Use `api_key` parameter for standard Bearer token authentication
- **X-API-PASSWORD**: Use `api_password` parameter for password-based header authentication

#### Supported Endpoints:
- **GET /products**: Retrieve all products
- **GET /products/{id}**: Get specific product details
- **POST /filter-products**: Advanced product filtering (for external APIs)

#### Example: External API Integration (e.g., bww-store.com)

```python
from product_api import ProductAPI

# Initialize with API password for external service
api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='your_password')

# Filter products by multiple criteria
result = api.filter_products(
    colors=['أحمر', 'أزرق'],
    sizes=['M', 'L', 'XL'],
    search='قميص',
    material='قطن'
)

products = result.get('products', [])
```

**POST /filter-products** supports the following filters:
- `colors`: List of color names (e.g., ['أحمر', 'أزرق', 'أخضر'])
- `search`: Search query string
- `product_code`: Specific product code
- `sizes`: List of sizes (e.g., ['S', 'M', 'L', 'XL'])
- `material`: Material type filter (e.g., 'قطن', 'بوليستر')
- `sku_code`: SKU code filter

**Request Headers:**
```
Accept: application/json
Content-Type: application/json
X-API-PASSWORD: your_api_password
Accept-Language: ar
```

**Request Body Example:**
```json
{
  "colors": ["أحمر", "أزرق"],
  "sizes": ["M", "L"],
  "search": "قميص",
  "material": "قطن"
}
```

**Response Example:**
```json
{
  "success": true,
  "products": [
    {
      "product_id": "TS001",
      "name": "قميص أحمر قطن",
      "price": 350,
      "color": "أحمر",
      "sizes_available": ["M", "L", "XL"],
      "material": "قطن",
      "rating": 4.5,
      "category": "قمصان"
    }
  ]
}
```

### REST API Endpoints

The chatbot provides RESTful API endpoints for integration:

#### Base URL
```
https://your-domain.com/api/v1
```

#### Authentication
```
Authorization: Bearer YOUR_API_TOKEN
```

#### Core Endpoints

##### 1. Health Check
**GET** `/`

Check if the API is running.

**Response:**
```json
{
  "status": "active",
  "service": "E-commerce Chatbot API",
  "version": "1.0.0"
}
```

##### 2. Chat with Bot
**POST** `/chat`

Send a message to the chatbot.

**Request Body:**
```json
{
  "user_id": "user123",
  "message": "بكام التيشيرت؟",
  "platform": "facebook"
}
```

**Response:**
```json
{
  "user_id": "user123",
  "response": {
    "type": "products",
    "text": "📦 تيشيرت قطن أبيض...",
    "products": [...]
  },
  "platform": "facebook"
}
```

##### 3. Get Products
**GET** `/products`

Get all products or search/filter products.

**Query Parameters:**
- `q` (optional): Search query
- `category` (optional): Filter by category
- `min_price` (optional): Minimum price
- `max_price` (optional): Maximum price

**Examples:**
```
GET /products
GET /products?q=تيشيرت
GET /products?category=T-shirts
GET /products?min_price=300&max_price=500
```

**Response:**
```json
{
  "products": [
    {
      "product_id": "TS001",
      "name": "تيشيرت قطن أبيض كلاسيك",
      "price": 350,
      "sizes_available": ["M", "L", "XL"],
      "stock_quantity": {...},
      "image_url": "...",
      "category": "T-shirts",
      "tags": [...]
    }
  ]
}
```

##### 4. Get Product by ID
**GET** `/products/<product_id>`

Get details of a specific product.

**Example:**
```
GET /products/TS001
```

**Response:**
```json
{
  "product": {
    "product_id": "TS001",
    "name": "تيشيرت قطن أبيض كلاسيك",
    "price": 350,
    ...
  }
}
```

##### 5. Check Product Availability
**GET** `/products/<product_id>/availability`

Check if a product is available.

**Query Parameters:**
- `size` (optional): Specific size to check

**Example:**
```
GET /products/TS001/availability?size=L
```

**Response:**
```json
{
  "available": true,
  "quantity": 18,
  "size": "L",
  "product_name": "تيشيرت قطن أبيض كلاسيك",
  "message": "متوفر 18 قطعة"
}
```

##### 6. Get Recommendations
**GET** `/recommendations/<user_id>`

Get personalized product recommendations.

**Query Parameters:**
- `limit` (optional, default: 5): Number of recommendations

**Example:**
```
GET /recommendations/user123?limit=3
```

**Response:**
```json
{
  "recommendations": [
    {
      "product_id": "TS001",
      "name": "تيشيرت قطن أبيض كلاسيك",
      ...
    }
  ]
}
```

##### 7. Create Order
**POST** `/orders`

Create a new order.

**Request Body:**
```json
{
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
}
```

**Response:**
```json
{
  "order": {
    "order_id": "ORD-20231201-ABC123",
    "user_id": "user123",
    "items": [...],
    "status": "pending",
    "total": 700,
    "created_at": "2023-12-01T10:00:00",
    ...
  }
}
```

##### 8. Track Order
**GET** `/orders/<order_id>`

Track an order's status.

**Example:**
```
GET /orders/ORD-20231201-ABC123
```

**Response:**
```json
{
  "tracking_info": "🚚 معلومات الطلب #ORD-20231201-ABC123\n\n..."
}
```

##### 9. Get/Update Lead
**GET/PUT** `/leads/<user_id>`

Get or update lead information.

**GET Example:**
```
GET /leads/user123
```

**PUT Example:**
```json
{
  "stage": "interested",
  "labels": ["hot", "vip"]
}
```

**Response:**
```json
{
  "lead": {
    "user_id": "user123",
    "stage": "interested",
    "labels": ["hot", "vip"],
    ...
  }
}
```

##### 10. Get Lead Statistics
**GET** `/leads/stats`

Get overall lead statistics.

**Response:**
```json
{
  "statistics": {
    "total_leads": 50,
    "by_stage": {
      "new": 10,
      "interested": 20,
      "converted": 15
    },
    "by_label": {
      "hot": 5,
      "warm": 15
    },
    "by_platform": {
      "facebook": 20,
      "instagram": 15,
      "whatsapp": 15
    }
  }
}
```

##### 11. Facebook Messenger Webhook
**GET/POST** `/webhook/facebook`

Facebook Messenger webhook for receiving messages.

**GET**: Webhook verification
**POST**: Receive messages from Facebook

##### 12. Instagram Webhook
**GET/POST** `/webhook/instagram`

Instagram webhook for receiving messages and comments.

##### 13. WhatsApp Webhook
**GET/POST** `/webhook/whatsapp`

WhatsApp webhook for receiving messages.

### Error Responses

All endpoints return appropriate HTTP status codes:

- `200 OK`: Success
- `201 Created`: Resource created
- `400 Bad Request`: Invalid request
- `403 Forbidden`: Forbidden
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

**Error Response Format:**
```json
{
  "error": "Error message description"
}

---

## 🧪 Testing Resources

### Postman Collection

**📁 File:** `docs/resources/Postman_Collection.json`

Import this collection into Postman to test all API endpoints:

```json
{
  "info": {
    "name": "E-commerce Chatbot API",
    "description": "Complete API testing collection for the chatbot",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Chat",
      "request": {
        "method": "POST",
        "header": [
          {"key": "Content-Type", "value": "application/json"},
          {"key": "Authorization", "value": "Bearer YOUR_TOKEN"}
        ],
        "body": {
          "mode": "raw",
          "raw": "{\"message\": \"عايز تيشيرت\", \"user_id\": \"test_user\"}"
        },
        "url": {"raw": "{{base_url}}/api/v1/chat"}
      }
    }
  ],
  "variable": [
    {"key": "base_url", "value": "https://your-domain.com"}
  ]
}
```

### Test Scripts

#### Unit Tests
```bash
# Run all unit tests
python -m pytest tests/ -v

# Run specific test file
python -m pytest tests/test_chatbot.py -v

# Run with coverage
python -m pytest tests/ --cov=. --cov-report=html
```

#### Integration Tests
```bash
# Test external API integrations
python tests/test_external_api.py

# Test social media integrations
python tests/test_social_media.py

# Test database operations
python tests/test_database.py
```

#### Egyptian Dialect Tests
```bash
# Test dialect recognition
python -c "
from egyptian_nlp import EgyptianNLP
nlp = EgyptianNLP()
result = nlp.process_text('عايز تيشيرت')
print('Dialect processed:', result)
"
```

### Test Data

#### Sample Products JSON
```json
[
  {
    "id": "tshirt_001",
    "name": "تيشيرت قطن أبيض",
    "price": 150,
    "category": "ملابس",
    "sizes": ["S", "M", "L", "XL"],
    "colors": ["أبيض", "أسود", "أزرق"],
    "description": "تيشيرت قطن مريح 100%"
  }
]
```

#### Sample Conversations
- **User:** `عايز تيشيرت` → **Bot:** `بالتأكيد! إيه اللون والمقاس اللي عايزه؟`
- **User:** `بكام البنطلون؟` → **Bot:** `البنطلون بـ200 جنيه. عايز تشوفه؟`
- **User:** `طلبي وصل فين؟` → **Bot:** `طلبك في الطريق وهيوصل خلال يومين`

---

## 💻 Development Resources

### Technology Stack

- **Python 3.9+** - Core programming language
- **Gradio 4.0+** - Web interface framework
- **Flask** - REST API framework
- **Natural Language Processing** - Egyptian dialect processing
- **Speech Recognition** - Voice input processing
- **SQLite/PostgreSQL** - Database storage

### Development Environment

#### Requirements
```txt
gradio>=4.0.0
flask>=2.0.0
requests>=2.25.0
python-dotenv>=0.19.0
speechrecognition>=3.8.0
pyaudio>=0.2.14
facebook-sdk>=3.1.0
twilio>=7.0.0
```

#### Environment Setup
```bash
# Clone repository
git clone https://github.com/Yoans-Adel/Chatbot-E-commerce-Assistance-bot.git
cd Chatbot-E-commerce-Assistance-bot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run setup
python setup_project.py
```

### Code Structure

```
├── gradio_app.py          # Main Gradio interface
├── chatbot_engine.py      # Core chatbot logic
├── egyptian_nlp.py        # Egyptian dialect processing
├── database_handler.py    # Product and data management
├── faq_system.py          # FAQ processing
├── lead_manager.py        # Customer lead management
├── recommendation_engine.py # Product recommendations
├── order_tracker.py       # Order status tracking
├── config.py              # Configuration settings
└── app.py                 # Flask API server
```

### Development Commands

```bash
# Run locally
python gradio_app.py

# Run API server
python app.py

# Run tests
python -m pytest tests/

# Format code
black .
isort .

# Lint code
flake8 .
```

---

## 🚀 Deployment Assets

### Docker Configuration

#### Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 7860

CMD ["python", "gradio_app.py"]
```

#### Docker Compose
```yaml
version: '3.8'
services:
  chatbot:
    build: .
    ports:
      - "7860:7860"
    environment:
      - ENV=production
    volumes:
      - ./data:/app/data
```

### Cloud Deployment

#### Heroku
```yaml
# Procfile
web: python app.py

# requirements.txt (Heroku specific)
gradio>=4.0.0
flask>=2.0.0
gunicorn>=20.1.0
```

#### AWS/GCP
- **EC2 Instance**: t3.medium or equivalent
- **Memory**: 2GB RAM minimum
- **Storage**: 10GB SSD
- **Python**: 3.9+ runtime

### Environment Variables

```bash
# Core Configuration
ENV=production
DEBUG=false

# API Keys
FACEBOOK_PAGE_ACCESS_TOKEN=your_facebook_token
WHATSAPP_ACCESS_TOKEN=your_whatsapp_token
STRIPE_SECRET_KEY=your_stripe_key

# Database
DATABASE_URL=postgresql://user:pass@host:5432/db

# External APIs
SHOPIFY_STORE_URL=your-store.myshopify.com
SHOPIFY_API_KEY=your_api_key
```

---

## 📞 Support & Community

### Getting Help

- **📖 Documentation**: [Full Documentation](docs/)
- **🐛 Issues**: [GitHub Issues](https://github.com/Yoans-Adel/Chatbot-E-commerce-Assistance-bot/issues)
- **💬 Discussions**: [GitHub Discussions](https://github.com/Yoans-Adel/Chatbot-E-commerce-Assistance-bot/discussions)
- **📧 Email**: Contact maintainers

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

### License

**MIT License** - Open source and free to use

---

**🌟 Ready to build amazing chatbot experiences!**

**Made with ❤️ in Egypt | صُنع بـ ❤️ في مصر**