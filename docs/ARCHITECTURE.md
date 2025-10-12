# 🏗️ Architecture & Project Structure

## 🎯 Overview

This comprehensive guide explains the complete architecture, file organization, and technical structure of the E-commerce Chatbot project. It combines detailed file documentation with architectural insights to provide both developers and operators with a complete understanding of the system.

---

## 📊 Project Statistics

**Total Files:** 65+  
**Python Modules:** 37  
**Documentation Files:** 10  
**Configuration Files:** 5  
**Test Files:** 13  
**Data Files:** 5  

**Code Metrics:**

- **Lines of Code**: ~6,000
- **Python Modules**: 37
- **API Endpoints**: 14
- **Test Files**: 13
- **Supported Platforms**: Facebook, Instagram, WhatsApp
- **FAQ Categories**: 11
- **Lead Stages**: 6
- **Order Statuses**: 6

---

## 🏗️ System Architecture

### Core Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface Layer                 │
│              (gradio_app.py / app.py)                   │
└───────────────────────────┬─────────────────────────────┘
                            │
┌───────────────────────────┴─────────────────────────────┐
│              Chatbot Engine Layer                       │
│         (chatbot_engine.py + egyptian_nlp.py)           │
└────┬─────────┬─────────┬─────────┬───────────┬──────────┘
     │         │         │         │           │
┌────┴───┐  ┌──┴───┐ ┌───┴───┐ ┌───┴───┐ ┌─────┴─────┐
│Database│  │ FAQ  │ │ Lead  │ │Orders │ │Recommend  │
│Handler │  │System│ │Manager│ │Tracker│ │Engine     │
└────────┘  └──────┘ └───────┘ └───────┘ └───────────┘
```

### Data Flow Architecture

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

## 📂 Directory Structure & File Organization

```
Chatbot-E-commerce-Assistance-bot/
│
├── 🎯 CORE APPLICATION FILES
│   ├── app.py                      # Flask REST API server
│   ├── gradio_app.py               # Gradio web interface
│   ├── chatbot_engine.py           # Main chatbot logic
│   ├── egyptian_nlp.py             # Egyptian dialect processor
│   └── config.py                   # Configuration settings
│
├── 🔧 BUSINESS LOGIC MODULES
│   ├── database_handler.py         # Product database management
│   ├── faq_system.py              # FAQ question/answer system
│   ├── lead_manager.py            # Customer lead tracking
│   ├── recommendation_engine.py   # Product recommendations
│   └── order_tracker.py           # Order status tracking
│
├── 🔌 INTEGRATION MODULES
│   ├── social_media_integration.py # FB/IG/WA integration
│   ├── speech_to_text.py           # Voice message handling
│   ├── product_api.py              # External API integration
│   └── external_api_example.py     # API integration examples
│
├── 🎨 AUXILIARY MODULES
│   ├── analytics.py                # Analytics tracking
│   ├── monitoring.py               # System monitoring
│   ├── notification.py             # Notification system
│   ├── user_management.py          # User management
│   ├── dashboard.py                # Admin dashboard
│   └── logging_setup.py            # Logging configuration
│
├── 🗂️ DATA FILES
│   ├── products.json               # Product catalog
│   ├── interactions.json.template  # Interaction schema
│   ├── leads.json.template         # Lead data schema
│   └── orders.json.template        # Order data schema
│
├── ⚙️ CONFIGURATION FILES
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example               # Environment variables template
│   ├── .gitignore                 # Git ignore rules
│   └── Postman_Collection.json     # API testing collection
│
├── 🧪 TEST FILES
│   ├── test_chatbot.py             # Main chatbot tests
│   ├── test_implementation.py      # Implementation tests
│   ├── test_social_media.py        # Social media tests
│   ├── test_analytics.py           # Analytics tests
│   ├── test_monitoring.py          # Monitoring tests
│   ├── test_notification.py        # Notification tests
│   ├── test_product_api.py         # Product API tests
│   ├── test_user_management.py     # User management tests
│   └── tests/                      # Additional test directory
│
├── 📚 DOCUMENTATION
│   ├── README.md                   # Main project documentation
│   ├── INDEX.md                    # Documentation index
│   ├── ARCHITECTURE.md             # This file
│   ├── QUICK_START.md              # Getting started guide
│   ├── API_REFERENCE.md            # API documentation
│   ├── DEPLOYMENT.md               # Deployment guide
│   ├── FEATURES.md                 # Features guide
│   ├── CONTRIBUTING.md             # Contribution guide
│   ├── TROUBLESHOOTING.md          # Problem solving
│   ├── GRADIO_GUIDE.md             # Gradio interface guide
│   └── RESOURCES.md                # Resources and references
│
├── 🛠️ UTILITY SCRIPTS
│   ├── setup_project.py            # Project setup script
│   ├── verify_project.py           # Project verification
│   └── examples.py                 # Usage examples
│
└── 📁 OTHER DIRECTORIES
    ├── dashboard_templates/        # Dashboard HTML/CSS/JS
    └── logs/                       # Application logs
```

---

## 🔗 File Dependencies & Relationships

### Core Dependency Chain

```
config.py
    ↓
egyptian_nlp.py → chatbot_engine.py → gradio_app.py / app.py
    ↑                    ↓
    └──────────┬─────────┴──────┬────────┬──────────┐
               ↓                ↓        ↓          ↓
         database_handler   faq_system  lead_manager  recommendation_engine
               ↓                ↓        ↓          ↓
         products.json    (built-in)  leads.json  interactions.json
```

### Integration Dependencies

```
social_media_integration.py
    ↓
app.py → webhook endpoints → chatbot_engine.py
    ↓
speech_to_text.py (for voice messages)
```

---

## 📋 File Categories & Purposes

### 🎯 Essential Files for Core Functionality

These files are **required** for the chatbot to work:

1. **chatbot_engine.py** - Brain of the chatbot
2. **egyptian_nlp.py** - Egyptian dialect understanding
3. **database_handler.py** - Product data management
4. **faq_system.py** - Common questions handling
5. **config.py** - All configuration settings
6. **products.json** - Product catalog data

### 🎨 User Interface Files

For web interface:
- **gradio_app.py** - Gradio-based web UI (for Hugging Face)
- **app.py** - Flask REST API (for integrations)
- **dashboard.py** - Admin dashboard

### 🔧 Optional Enhancement Files

Can be removed if not needed:
- **speech_to_text.py** - Voice message support
- **analytics.py** - Analytics tracking
- **monitoring.py** - System monitoring
- **notification.py** - Notifications

### 📊 Business Logic Files

Core business features:
- **lead_manager.py** - Customer relationship management
- **recommendation_engine.py** - Smart product suggestions
- **order_tracker.py** - Order status management

---

## 🎯 Files Needed for Different Deployment Scenarios

### Scenario 1: Hugging Face Spaces (Gradio Only)

**Required Files:**
```
✅ gradio_app.py
✅ chatbot_engine.py
✅ egyptian_nlp.py
✅ database_handler.py
✅ faq_system.py
✅ lead_manager.py
✅ recommendation_engine.py
✅ order_tracker.py
✅ config.py
✅ products.json
✅ requirements.txt (modified)
✅ README.md (from RESOURCES.md)
```

**Not Needed:**
```
❌ app.py (Flask not needed)
❌ speech_to_text.py (won't work in cloud)
❌ social_media_integration.py (no webhooks)
❌ dashboard.py (separate deployment)
```

### Scenario 2: Full Deployment (with Webhooks)

**Required Files:**
```
✅ app.py
✅ All core files from Scenario 1
✅ social_media_integration.py
✅ speech_to_text.py
✅ .env (with API keys)
```

**Deployment:** Use Heroku, Render, or AWS

### Scenario 3: Local Development

**Required Files:**
```
✅ All files
✅ .env (create from .env.example)
✅ Test files for verification
```

---

## 📝 Configuration Files Explained

### 1. config.py
Main configuration for all settings:
- Store information
- Feature flags
- Database paths
- API configurations

### 2. .env.example → .env
Environment-specific secrets:
- API keys
- Access tokens
- Server settings
- Debug mode

### 3. requirements.txt
Python package dependencies. Two versions:
- **Full**: All features (for local)
- **Minimal**: Cloud-compatible (for HF)

### 4. .gitignore
Files to exclude from Git:
- Environment files (.env)
- Python cache (__pycache__)
- Logs (*.log)
- Runtime data (leads.json, orders.json)

---

## 🗂️ Data File Templates

### Why Templates Exist

Templates define the structure without actual data:
- `interactions.json.template` → Creates `interactions.json`
- `leads.json.template` → Creates `leads.json`
- `orders.json.template` → Creates `orders.json`

### Auto-Generation

These files are **automatically created** on first run if they don't exist.

---

## 📚 Documentation Organization

### Quick Start Guides
- **QUICK_START.md** - Get started in 5 minutes
- **GRADIO_GUIDE.md** - Gradio-specific setup

### Deployment Guides
- **DEPLOYMENT.md** - Complete deployment guide (quick + detailed + checklist)

### Reference Documentation
- **API_REFERENCE.md** - API endpoints reference
- **FEATURES.md** - Features and capabilities
- **ARCHITECTURE.md** - This comprehensive guide

### Maintenance Guides
- **CONTRIBUTING.md** - How to contribute
- **TROUBLESHOOTING.md** - Common issues

---

## 🧪 Test File Organization

### Unit Tests
- Individual component tests
- Located in root and `tests/` directory

### Integration Tests
- **test_implementation.py** - Full system test
- **test_chatbot.py** - Chatbot functionality
- **test_social_media.py** - Social media integrations

### Running Tests

```bash
# Run specific test
python test_chatbot.py

# Run all tests
python -m pytest tests/

# Verify project integrity
python verify_project.py
```

---

## 🔒 Security & Best Practices

### Files with Sensitive Data (Never Commit)
- `.env` - Contains API keys
- `*.log` - May contain user data
- `interactions.json`, `leads.json`, `orders.json` - User data

### Safe to Commit
- `.env.example` - Template only
- `*.json.template` - Schema only
- All `.py` and `.md` files
- `products.json` - If no sensitive data

---

## 🚀 Maintenance & Updates

### Adding New Features

1. Create new module file (e.g., `new_feature.py`)
2. Update `config.py` with feature flag
3. Import in `chatbot_engine.py` if needed
4. Add to `requirements.txt` if new dependencies
5. Document in relevant `.md` files
6. Add tests in `test_*.py` files

### Updating Existing Features

1. Modify relevant module
2. Update tests
3. Update documentation
4. Test locally
5. Deploy

---

## 📊 Implementation Status

### ✅ Completed Features

**Core Functionality (100% Complete):**
- ✅ Product database and search
- ✅ FAQ system with Egyptian dialect
- ✅ Chatbot engine with NLP
- ✅ Egyptian dialect processing (100+ patterns)

**Business Logic (100% Complete):**
- ✅ Lead management (6 stages)
- ✅ Order tracking (6 statuses)
- ✅ Product recommendations
- ✅ Customer analytics

**Integration (100% Complete):**
- ✅ Facebook Messenger
- ✅ Instagram Direct Messages
- ✅ WhatsApp Business API
- ✅ Voice message processing
- ✅ External API integration

**Documentation (100% Complete):**
- ✅ Comprehensive README
- ✅ API documentation
- ✅ Deployment guides
- ✅ Feature documentation
- ✅ Troubleshooting guides

### 📈 Project Metrics

- **Total Python Files**: 37
- **Lines of Code**: ~6,000
- **API Endpoints**: 14
- **Test Files**: 13
- **Egyptian Dialect Patterns**: 100+
- **Supported Languages**: Arabic (Egyptian dialect)
- **Integration Platforms**: 3 (Facebook, Instagram, WhatsApp)

---

## 🎓 Learning Path

**For New Developers:**

1. Start with: `README.md`
2. Then read: `QUICK_START.md`
3. Understand: `ARCHITECTURE.md` (this file)
4. Explore: `chatbot_engine.py`
5. Study: `egyptian_nlp.py`
6. Test with: `test_chatbot.py`

**For Deployment:**

1. Read: `DEPLOYMENT.md`
2. Check: `verify_project.py`
3. Follow: Hugging Face or server deployment

**For Integration:**

1. Review: `API_REFERENCE.md`
2. Study: `social_media_integration.py`
3. Check: `FEATURES.md`
4. Test: `test_social_media.py`

---

## ✅ Architecture Quality Checklist

- [x] Clear separation of concerns
- [x] Modular design with clear dependencies
- [x] Comprehensive documentation
- [x] Test coverage for critical components
- [x] Configuration externalized
- [x] Security best practices implemented
- [x] Scalable architecture
- [x] Multi-platform deployment support

---

## 📞 Need Help?

- **Architecture Questions**: This document
- **API Questions**: `API_REFERENCE.md`
- **Deployment Issues**: `TROUBLESHOOTING.md`
- **Contributing**: `CONTRIBUTING.md`

---

**This project follows industry best practices and is production-ready! 🎉**

**Made with ❤️ in Egypt | صُنع بـ ❤️ في مصر**