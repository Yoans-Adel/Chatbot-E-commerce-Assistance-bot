# 🔧 Troubleshooting Guide

This guide helps you solve common issues when setting up and running the E-commerce Chatbot.

## 📋 Table of Contents

- [Installation Issues](#installation-issues)
- [Configuration Problems](#configuration-problems)
- [Runtime Errors](#runtime-errors)
- [API Integration Issues](#api-integration-issues)
- [Data File Issues](#data-file-issues)
- [Performance Issues](#performance-issues)
- [Deployment Issues](#deployment-issues)

---

## 🔨 Installation Issues

### Problem: `pip install` fails with dependency conflicts

**Symptoms:**
```
ERROR: Cannot install package due to conflicting dependencies
```

**Solution:**
1. Create a fresh virtual environment:
   ```bash
   python -m venv venv_new
   source venv_new/bin/activate
   ```

2. Upgrade pip:
   ```bash
   pip install --upgrade pip
   ```

3. Install dependencies one by one if bulk install fails:
   ```bash
   pip install flask
   pip install transformers torch
   pip install -r requirements.txt
   ```

4. If torch installation fails, install CPU-only version:
   ```bash
   pip install torch --index-url https://download.pytorch.org/whl/cpu
   ```

### Problem: `ModuleNotFoundError` when running the application

**Symptoms:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
1. Verify virtual environment is activated:
   ```bash
   which python  # Should show path in venv directory
   ```

2. Install missing module:
   ```bash
   pip install <missing_module>
   ```

3. Reinstall all requirements:
   ```bash
   pip install -r requirements.txt
   ```

### Problem: Python version incompatibility

**Symptoms:**
```
SyntaxError or feature not supported in this Python version
```

**Solution:**
- Ensure Python 3.8 or higher:
  ```bash
  python --version
  ```
- If lower version, upgrade Python or use pyenv:
  ```bash
  pyenv install 3.12
  pyenv local 3.12
  ```

---

## ⚙️ Configuration Problems

### Problem: `.env` file not found

**Symptoms:**
```
FileNotFoundError: .env file not found
```

**Solution:**
1. Create .env from template:
   ```bash
   cp .env.example .env
   ```

2. Edit .env with your credentials:
   ```bash
   nano .env  # or use any text editor
   ```

### Problem: Invalid API keys or tokens

**Symptoms:**
- Webhooks fail verification
- API calls return 403 Forbidden
- Social media integration doesn't work

**Solution:**
1. Verify API keys in `.env` are correct
2. Check for extra spaces or quotes
3. Regenerate keys from platform if expired:
   - Facebook: https://developers.facebook.com/
   - Instagram: Same as Facebook (uses Graph API)
   - WhatsApp: https://business.whatsapp.com/

### Problem: Config values not loading

**Symptoms:**
```
AttributeError: module 'config' has no attribute 'STORE_CONFIG'
```

**Solution:**
1. Check config.py syntax:
   ```bash
   python -m py_compile config.py
   ```

2. Verify no typos in config variable names

3. Restart application after config changes

---

## 🐛 Runtime Errors

### Problem: Port already in use

**Symptoms:**
```
OSError: [Errno 48] Address already in use
```

**Solution:**
1. Find process using port:
   ```bash
   # Linux/Mac
   lsof -i :5000
   
   # Windows
   netstat -ano | findstr :5000
   ```

2. Kill the process:
   ```bash
   # Linux/Mac
   kill -9 <PID>
   
   # Windows
   taskkill /PID <PID> /F
   ```

3. Or use different port in .env:
   ```
   FLASK_PORT=5001
   ```

### Problem: JSON decode errors

**Symptoms:**
```
json.decoder.JSONDecodeError: Expecting value
```

**Solution:**
1. Check if data files are valid JSON:
   ```bash
   python -m json.tool products.json
   ```

2. If corrupted, restore from template:
   ```bash
   cp products.json products.json.backup
   # Fix manually or restore from git
   git checkout products.json
   ```

3. Ensure UTF-8 encoding for Arabic text

### Problem: Arabic text displays as ??? or boxes

**Symptoms:**
- Arabic characters show as question marks
- Mojibake in logs or output

**Solution:**
1. Ensure terminal supports UTF-8:
   ```bash
   export LANG=en_US.UTF-8
   export LC_ALL=en_US.UTF-8
   ```

2. In Python files, add encoding declaration:
   ```python
   # -*- coding: utf-8 -*-
   ```

3. For Windows, change console code page:
   ```cmd
   chcp 65001
   ```

### Problem: Chatbot doesn't understand Egyptian dialect

**Symptoms:**
- Bot responds with "I don't understand"
- Egyptian phrases not recognized

**Solution:**
1. Check NLP_ENGINE in config.py:
   ```python
   NLP_ENGINE = "egyptian"  # Should be "egyptian" not "arabic_llm"
   ```

2. Verify egyptian_nlp.py is present

3. Check FAQ patterns match dialect in faq_system.py

4. Add more patterns to egyptian_nlp.py

---

## 🔗 API Integration Issues

### Problem: Facebook webhook verification fails

**Symptoms:**
```
Webhook verification failed
```

**Solution:**
1. Ensure FACEBOOK_VERIFY_TOKEN matches in:
   - `.env` file
   - Facebook App Settings
   - Webhook configuration

2. Webhook URL must be HTTPS (use ngrok for local testing):
   ```bash
   ngrok http 5000
   ```

3. Verify webhook endpoint is accessible:
   ```bash
   curl https://your-domain.com/webhook/facebook?hub.mode=subscribe&hub.verify_token=YOUR_TOKEN&hub.challenge=test
   ```

### Problem: WhatsApp messages not received

**Symptoms:**
- No webhook calls from WhatsApp
- Messages sent but not received

**Solution:**
1. Verify webhook URL is registered correctly
2. Check WHATSAPP_ACCESS_TOKEN is valid
3. Ensure phone number is registered with WhatsApp Business API
4. Check webhook logs for errors

### Problem: Instagram integration not working

**Symptoms:**
- Cannot connect Instagram account
- Messages not delivered

**Solution:**
1. Verify Instagram account is a Business account
2. Link Instagram to Facebook Page
3. Get permissions for Instagram messaging
4. Use same tokens as Facebook Messenger

---

## 📁 Data File Issues

### Problem: Data files not created automatically

**Symptoms:**
- `leads.json` not found
- `interactions.json` missing
- Application crashes on first run

**Solution:**
1. Create empty data files from templates:
   ```bash
   cp interactions.json.template interactions.json
   cp leads.json.template leads.json
   cp orders.json.template orders.json
   ```

2. Replace template content with empty object:
   ```bash
   echo '{}' > interactions.json
   echo '{}' > leads.json
   echo '{}' > orders.json
   ```

### Problem: Products not showing

**Symptoms:**
- Search returns no results
- "No products found" error

**Solution:**
1. Check products.json has valid data:
   ```bash
   python -c "import json; print(len(json.load(open('products.json'))))"
   ```

2. Verify product structure matches schema

3. Add sample products from template

### Problem: Permission denied on data files

**Symptoms:**
```
PermissionError: [Errno 13] Permission denied: 'leads.json'
```

**Solution:**
1. Fix file permissions:
   ```bash
   chmod 644 *.json
   ```

2. Check directory permissions:
   ```bash
   chmod 755 .
   ```

---

## ⚡ Performance Issues

### Problem: Slow response times

**Symptoms:**
- API takes >5 seconds to respond
- Chatbot is sluggish

**Solution:**
1. Check if model is loading on each request (should cache)

2. Reduce max_products_per_response in config.py:
   ```python
   'max_products_per_response': 3  # Instead of 5
   ```

3. Enable caching for frequently accessed data

4. Monitor CPU/memory usage:
   ```bash
   top  # or htop
   ```

### Problem: High memory usage

**Symptoms:**
- Application uses >2GB RAM
- Server becomes unresponsive

**Solution:**
1. Use lighter NLP model:
   ```python
   NLP_ENGINE = "egyptian"  # Lighter than "arabic_llm"
   ```

2. Disable unused features in config.py:
   ```python
   FEATURES = {
       'analytics': False,
       'image_recognition': False,
       ...
   }
   ```

3. Restart application periodically

---

## 🚀 Deployment Issues

### Problem: Application crashes in production

**Symptoms:**
- Works locally but fails on server
- 500 Internal Server Error

**Solution:**
1. Check production logs:
   ```bash
   tail -f logs/chatbot.log
   ```

2. Set DEBUG_MODE=False in production:
   ```
   DEBUG_MODE=False
   ```

3. Use production WSGI server (not Flask dev server):
   ```bash
   pip install gunicorn
   gunicorn app:app
   ```

### Problem: Environment variables not loading on server

**Symptoms:**
- Config values are None
- API keys not found

**Solution:**
1. Ensure .env is in same directory as app.py

2. Or set environment variables directly:
   ```bash
   export FACEBOOK_PAGE_ACCESS_TOKEN=your_token
   ```

3. For systemd service, add to service file:
   ```ini
   [Service]
   EnvironmentFile=/path/to/.env
   ```

### Problem: HTTPS/SSL issues

**Symptoms:**
- Webhooks require HTTPS
- SSL certificate errors

**Solution:**
1. Use reverse proxy (nginx) with SSL:
   ```nginx
   server {
       listen 443 ssl;
       ssl_certificate /path/to/cert.pem;
       ssl_certificate_key /path/to/key.pem;
       
       location / {
           proxy_pass http://localhost:5000;
       }
   }
   ```

2. Or use Certbot for free SSL:
   ```bash
   sudo certbot --nginx
   ```

---

## 🧪 Testing & Debugging

### Enable Debug Mode

1. Set in .env:
   ```
   DEBUG_MODE=True
   ```

2. Check detailed logs in `logs/chatbot.log`

3. Use Python debugger:
   ```python
   import pdb; pdb.set_trace()
   ```

### Test Individual Components

```bash
# Test chatbot engine
python -c "from chatbot_engine import ChatbotEngine; bot = ChatbotEngine(); print(bot.process_message('test', 'السلام عليكم'))"

# Test database
python -c "from database_handler import ProductDatabase; db = ProductDatabase(); print(db.search_products('تيشيرت'))"

# Test FAQ
python -c "from faq_system import FAQSystem; faq = FAQSystem(); print(faq.get_answer('ايه مواعيد العمل؟'))"
```

### Run All Tests

```bash
python test_chatbot.py
```

---

## 📞 Still Having Issues?

If you're still experiencing problems:

1. **Check Documentation:**
   - README.md - General overview
   - PROJECT_STRUCTURE.md - File organization
   - API_DOCUMENTATION.md - API details
   - QUICK_START.md - Setup guide

2. **Search Existing Issues:**
   - GitHub Issues: Check if someone else had the same problem

3. **Create New Issue:**
   - Include error messages
   - Steps to reproduce
   - Python version and OS
   - Relevant logs

4. **Community Help:**
   - Open a discussion on GitHub
   - Provide context and what you've tried

---

## 💡 Useful Commands

### Quick Diagnostics

```bash
# Check Python version
python --version

# Check installed packages
pip list

# Verify imports work
python -c "import flask, transformers; print('OK')"

# Test JSON files
python -m json.tool products.json

# Check port availability
nc -zv localhost 5000

# View recent logs
tail -20 logs/chatbot.log

# System info
uname -a  # Linux/Mac
systeminfo  # Windows
```

### Reset to Clean State

```bash
# Remove all data files (keeps products)
rm interactions.json leads.json orders.json

# Clear Python cache
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Reinstall dependencies
pip install --upgrade --force-reinstall -r requirements.txt

# Reset git (careful!)
git reset --hard HEAD
git clean -fd
```

---

*Last Updated: 2025-10-11*

**Remember:** Always backup your data and configuration files before making major changes!
