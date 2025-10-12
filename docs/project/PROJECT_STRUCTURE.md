# 📁 Project Structure Documentation

This document provides a comprehensive overview of the E-commerce Chatbot project structure, explaining the purpose of each file and directory.

## 🗂️ Directory Overview

```
Chatbot-E-commerce-Assistance-bot/
├── Core Application Files
├── Documentation Files
├── Configuration Files
├── Test Files
├── Data Templates
└── Frontend/UI Files
```

---

## 🔧 Core Application Files

### Main Application
- **`app.py`** - Flask REST API server
  - Main entry point for the application
  - Defines all API endpoints
  - Handles webhook integrations for social media platforms
  - Coordinates between different system components

### Engine & Processing
- **`chatbot_engine.py`** - Core chatbot logic
  - Natural language processing
  - Message routing and response generation
  - Conversation context management
  
- **`egyptian_nlp.py`** - Egyptian dialect NLP processor
  - Egyptian Arabic dialect understanding
  - Colloquial language normalization
  - Intent recognition for Egyptian phrases

- **`arabic_llm.py`** - Alternative Arabic language model
  - Advanced LLM-based Arabic processing
  - Fallback option for complex queries

### Business Logic Components
- **`database_handler.py`** - Product database management
  - CRUD operations for products
  - Search and filtering functionality
  - Stock management

- **`faq_system.py`** - FAQ handling system
  - 11 categories of frequently asked questions
  - Pattern matching for common queries
  - Egyptian dialect responses

- **`lead_manager.py`** - Customer relationship management
  - Lead tracking and stages
  - Customer labeling (hot, warm, cold, VIP)
  - Interaction history

- **`recommendation_engine.py`** - Product recommendation system
  - Personalized recommendations
  - Based on user behavior and preferences
  - Collaborative filtering

- **`order_tracker.py`** - Order management system
  - Order creation and tracking
  - Status updates (pending → delivered)
  - Delivery estimation

### Integration Modules
- **`social_media_integration.py`** - Social platform connectors
  - Facebook Messenger integration
  - Instagram messaging
  - WhatsApp Business API
  - Media handling (voice, images)

- **`speech_to_text.py`** - Voice message processing
  - Audio transcription
  - Egyptian dialect voice recognition

- **`product_api.py`** - External API integration
  - Connect to external e-commerce APIs
  - Product data synchronization

### Supporting Modules
- **`analytics.py`** - Analytics and metrics
  - User behavior tracking
  - Performance metrics
  - Conversion analytics

- **`monitoring.py`** - System monitoring
  - Health checks
  - Error tracking
  - Performance monitoring

- **`notification.py`** - Notification system
  - Alert management
  - Email/SMS notifications

- **`user_management.py`** - User account management
  - User authentication
  - Profile management

- **`dashboard.py`** - Admin dashboard backend
  - Admin interface logic
  - Configuration management

- **`logging_setup.py`** - Centralized logging
  - Log configuration
  - Log formatting

---

## 📚 Documentation Files

### Main Documentation
- **`README.md`** - Main project documentation (Arabic)
  - Project overview
  - Installation instructions
  - Usage examples
  - Features description

- **`README_HF.md`** - Hugging Face Hub documentation
  - Specific to Hugging Face Space deployment
  - Model card information

- **`README_SPACE.md`** - Hugging Face Space config
  - Minimal config file for Gradio Space

### Technical Documentation
- **`API_DOCUMENTATION.md`** - Complete API reference
  - All 14 API endpoints documented
  - Request/response examples
  - Error codes

- **`DEPLOYMENT_GUIDE.md`** - Deployment instructions
  - Production deployment steps
  - Server configuration
  - Security considerations

- **`QUICK_START.md`** - Quick setup guide
  - 5-minute start guide
  - Local development setup
  - Common troubleshooting

### Specialized Guides
- **`EGYPTIAN_DIALECT_GUIDE.md`** - Egyptian Arabic guide
  - Dialect patterns supported
  - Example phrases
  - Localization tips

- **`GRADIO_QUICKSTART.md`** - Gradio interface guide
  - Web UI setup
  - Interface customization

- **`HUGGINGFACE_DEPLOYMENT.md`** - HF deployment
  - Step-by-step HF Space setup
  - Environment configuration

- **`SOCIAL_MEDIA_TESTING.md`** - Social media testing
  - How to test webhooks
  - Platform setup guides

- **`EXTERNAL_API_INTEGRATION.md`** - External API guide
  - Third-party API integration
  - Example implementations

### Project Status
- **`PROJECT_SUMMARY.md`** - Project completion status
  - Feature checklist
  - Implementation status
  - Statistics

- **`IMPLEMENTATION_COMPLETE.md`** - Implementation notes
  - Completed features
  - Known limitations

---

## ⚙️ Configuration Files

### Environment & Dependencies
- **`requirements.txt`** - Python dependencies
  - All required packages
  - Version specifications

- **`.env.example`** - Environment variables template
  - API keys (Facebook, Instagram, WhatsApp)
  - Server configuration
  - Database paths

- **`.gitignore`** - Git ignore rules
  - Excludes sensitive files
  - Excludes generated files
  - Excludes cache

### Application Configuration
- **`config.py`** - Main configuration file
  - Store settings
  - Feature flags
  - Business logic parameters
  - Customizable settings

---

## 🧪 Test Files

### Main Tests
- **`test_chatbot.py`** - Comprehensive chatbot tests
  - End-to-end testing
  - Message processing tests
  - Integration tests

- **`examples.py`** - Usage examples
  - Code examples
  - Common scenarios
  - API usage demonstrations

- **`test_implementation.py`** - Implementation verification
  - Feature verification
  - System checks

### Component Tests
- **`test_social_media.py`** - Social media integration tests
- **`test_analytics.py`** - Analytics module tests
- **`test_monitoring.py`** - Monitoring system tests
- **`test_notification.py`** - Notification tests
- **`test_product_api.py`** - Product API tests
- **`test_user_management.py`** - User management tests

### Tests Directory
- **`tests/`** - Additional test files
  - Component-specific tests
  - Unit tests

---

## 📊 Data Files

### Product Data
- **`data/products.json`** - Product catalog
  - Active product inventory
  - Product details (name, price, sizes, images)
  - Stock quantities
  - **Should be customized** with your actual products

### Runtime Data (Auto-generated)
These files live under `data/` and are created and managed by the application:

- **`data/interactions.json`** - User interaction history
  - Product views
  - Search history
  - User preferences
  - **Auto-generated** - Do not commit to git

- **`data/leads.json`** - Customer/lead data
  - CRM information
  - Lead stages
  - Interaction counts
  - **Auto-generated** - Do not commit to git

- **`orders.json`** - Order records
  - Order history
  - Status tracking
  - **Auto-generated** - Do not commit to git

### Data Templates
- **`data/templates/interactions.json.template`** - Schema reference for interactions
- **`data/templates/leads.json.template`** - Schema reference for leads
- **`data/templates/orders.json.template`** - Schema reference for orders

### Testing Data
- **`Postman_Collection.json`** - API testing collection
  - Pre-configured API requests
  - Test scenarios
  - Import into Postman for testing

---

## 🎨 Frontend/UI Files

### Gradio Interface
- **`gradio_app.py`** - Web UI application
  - User-friendly chat interface
  - Product display
  - Demo/testing interface

### Dashboard
- **`dashboard_templates/`** - Admin dashboard files
  - HTML templates
  - JavaScript files
  - CSS styles
  - Dashboard assets

### External API Examples
- **`external_api_example.py`** - Integration examples
  - Sample code for connecting to external APIs
  - Reference implementation

---

## 🚀 Getting Started

### For Users (Running the Bot)
1. Read `README.md` for overview
2. Follow `QUICK_START.md` for setup
3. Configure `.env` with your settings
4. Customize `products.json` with your catalog
5. Run `python app.py`

### For Developers (Contributing)
1. Read `PROJECT_STRUCTURE.md` (this file)
2. Review `API_DOCUMENTATION.md`
3. Check `config.py` for customization options
4. Run `test_chatbot.py` to verify setup
5. Read component-specific documentation

### For Deployment
1. Follow `DEPLOYMENT_GUIDE.md`
2. For Hugging Face: Use `HUGGINGFACE_DEPLOYMENT.md`
3. For Gradio only: Use `GRADIO_QUICKSTART.md`

---

## 📝 File Naming Conventions

- **`*.py`** - Python source files
- **`*.json`** - Data and configuration files
- **`*.md`** - Markdown documentation
- **`*.template`** - Template files (for reference only)
- **`test_*.py`** - Test files
- **`*_example.py`** - Example/demo code

---

## 🔄 Data Flow

```
User Message → app.py → chatbot_engine.py
                           ↓
                      egyptian_nlp.py
                           ↓
     ┌─────────────────────┴─────────────────────┐
     ↓                     ↓                      ↓
faq_system.py    database_handler.py    order_tracker.py
     ↓                     ↓                      ↓
lead_manager.py   recommendation_engine.py   social_media_integration.py
     ↓                     ↓                      ↓
     └─────────────────────┬─────────────────────┘
                           ↓
                      Response → User
```

---

## 🔒 Security Notes

### Never Commit These Files
- `.env` - Contains sensitive API keys
- `*.log` - May contain sensitive data
- `interactions.json`, `leads.json`, `orders.json` - User data

### Safe to Commit
- `.env.example` - Template only
- `*.json.template` - Schema reference
- All `.py`, `.md` files
- `products.json` - If no sensitive data

---

## 🆘 Need Help?

- **General Setup**: See `QUICK_START.md`
- **API Questions**: See `API_DOCUMENTATION.md`
- **Deployment Issues**: See `DEPLOYMENT_GUIDE.md`
- **Egyptian Dialect**: See `EGYPTIAN_DIALECT_GUIDE.md`
- **Social Media**: See `SOCIAL_MEDIA_TESTING.md`

---

## 📊 Project Statistics

- **Total Python Files**: 30
- **Lines of Code**: ~5,300
- **API Endpoints**: 14
- **Test Files**: 8
- **Documentation Files**: 13
- **Supported Platforms**: 3 (Facebook, Instagram, WhatsApp)
- **FAQ Categories**: 11
- **Lead Stages**: 6
- **Order Statuses**: 6

---

*Last Updated: 2025-10-11*
