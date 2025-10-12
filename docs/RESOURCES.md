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

##### Chat Endpoint
```http
POST /api/v1/chat
Content-Type: application/json

{
  "message": "عايز تيشيرت",
  "user_id": "user123",
  "session_id": "session456"
}
```

**Response:**
```json
{
  "response": "بالتأكيد! عندي تيشيرتات قطن بألوان مختلفة. إيه اللون اللي عايزه؟",
  "products": [
    {
      "id": "tshirt_001",
      "name": "تيشيرت قطن أبيض",
      "price": 150,
      "available": true
    }
  ],
  "intent": "product_search",
  "confidence": 0.95
}
```

##### Product Search
```http
GET /api/v1/products/search?query=تيشيرت&category=ملابس
```

**Response:**
```json
{
  "products": [
    {
      "id": "prod_001",
      "name": "تيشيرت قطن",
      "price": 120,
      "category": "ملابس",
      "sizes": ["S", "M", "L", "XL"],
      "colors": ["أبيض", "أسود", "أزرق"]
    }
  ],
  "total": 1
}
```

##### Order Tracking
```http
GET /api/v1/orders/{order_id}/status
```

**Response:**
```json
{
  "order_id": "ORD_12345",
  "status": "shipped",
  "tracking_number": "EG123456789",
  "estimated_delivery": "2024-01-15",
  "items": [
    {
      "product_id": "tshirt_001",
      "quantity": 2,
      "price": 240
    }
  ]
}
```

### Webhook Endpoints

#### Facebook Messenger Webhook
```http
POST /webhooks/facebook
Content-Type: application/json
X-Hub-Signature-256: sha256=signature

{
  "object": "page",
  "entry": [
    {
      "messaging": [
        {
          "sender": {"id": "user_id"},
          "message": {"text": "عايز تيشيرت"}
        }
      ]
    }
  ]
}
```

#### WhatsApp Webhook
```http
POST /webhooks/whatsapp
Content-Type: application/json

{
  "messages": [
    {
      "from": "201234567890",
      "text": {"body": "عايز تيشيرت"}
    }
  ]
}
```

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