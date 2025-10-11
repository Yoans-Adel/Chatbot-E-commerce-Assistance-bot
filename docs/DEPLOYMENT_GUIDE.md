# دليل النشر والتشغيل
# Deployment Guide

## نظرة عامة
هذا الدليل يشرح كيفية نشر البوت على بيئة الإنتاج (Production).

## خيارات النشر

### 1. النشر على Heroku

#### الخطوات:
```bash
# تثبيت Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# تسجيل الدخول
heroku login

# إنشاء تطبيق جديد
heroku create your-chatbot-name

# إضافة متغيرات البيئة
heroku config:set FACEBOOK_PAGE_ACCESS_TOKEN=your_token
heroku config:set FACEBOOK_VERIFY_TOKEN=your_verify_token
# ... (أضف باقي المتغيرات)

# نشر التطبيق
git push heroku main

# فتح التطبيق
heroku open
```

#### إنشاء ملف `Procfile`:
```
web: python app.py
```

#### إنشاء ملف `runtime.txt`:
```
python-3.11.0
```

---

### 2. النشر على AWS EC2

#### الخطوات:
1. إنشاء EC2 instance (Ubuntu 22.04)
2. الاتصال بالـ instance:
```bash
ssh -i your-key.pem ubuntu@your-instance-ip
```

3. تثبيت المتطلبات:
```bash
sudo apt update
sudo apt install python3-pip python3-venv nginx -y
```

4. نسخ الملفات وإعداد البيئة:
```bash
git clone your-repo-url
cd Chatbot-E-commerce-Assistance-bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

5. إعداد Gunicorn:
```bash
pip install gunicorn
gunicorn --bind 0.0.0.0:5000 app:app
```

6. إعداد systemd service:
```bash
sudo nano /etc/systemd/system/chatbot.service
```

محتوى الملف:
```ini
[Unit]
Description=E-commerce Chatbot
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/Chatbot-E-commerce-Assistance-bot
Environment="PATH=/home/ubuntu/Chatbot-E-commerce-Assistance-bot/venv/bin"
ExecStart=/home/ubuntu/Chatbot-E-commerce-Assistance-bot/venv/bin/gunicorn --workers 3 --bind 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

7. تفعيل وتشغيل الخدمة:
```bash
sudo systemctl daemon-reload
sudo systemctl enable chatbot
sudo systemctl start chatbot
sudo systemctl status chatbot
```

8. إعداد Nginx:
```bash
sudo nano /etc/nginx/sites-available/chatbot
```

محتوى الملف:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

9. تفعيل الإعدادات:
```bash
sudo ln -s /etc/nginx/sites-available/chatbot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

### 3. النشر على Docker

#### إنشاء `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

#### إنشاء `docker-compose.yml`:
```yaml
version: '3.8'

services:
  chatbot:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FACEBOOK_PAGE_ACCESS_TOKEN=${FACEBOOK_PAGE_ACCESS_TOKEN}
      - FACEBOOK_VERIFY_TOKEN=${FACEBOOK_VERIFY_TOKEN}
      - INSTAGRAM_ACCESS_TOKEN=${INSTAGRAM_ACCESS_TOKEN}
      - WHATSAPP_ACCESS_TOKEN=${WHATSAPP_ACCESS_TOKEN}
    volumes:
      - ./products.json:/app/products.json
      - ./leads.json:/app/leads.json
      - ./orders.json:/app/orders.json
    restart: unless-stopped
```

#### بناء وتشغيل:
```bash
docker-compose up -d
```

---

## إعداد Webhooks

### Facebook Messenger

1. انتقل إلى [Facebook Developers](https://developers.facebook.com)
2. اختر تطبيقك أو أنشئ تطبيق جديد
3. أضف Messenger Platform
4. في قسم Webhooks:
   - Callback URL: `https://your-domain.com/webhook/facebook`
   - Verify Token: [نفس القيمة في .env]
5. اشترك في events:
   - `messages`
   - `messaging_postbacks`

### Instagram

1. في نفس تطبيق Facebook
2. أضف Instagram product
3. في Instagram Settings > Webhooks:
   - Callback URL: `https://your-domain.com/webhook/instagram`
   - Verify Token: [نفس القيمة في .env]
4. اشترك في events:
   - `messages`
   - `messaging_postbacks`
   - `message_reactions`

### WhatsApp Business API

1. انتقل إلى [Facebook Business](https://business.facebook.com)
2. أنشئ WhatsApp Business Account
3. في WhatsApp Manager > Configuration:
   - Webhook URL: `https://your-domain.com/webhook/whatsapp`
   - Verify Token: [نفس القيمة في .env]
4. اشترك في `messages` field

---

## SSL Certificate

### باستخدام Let's Encrypt:

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
sudo certbot renew --dry-run
```

---

## المراقبة والصيانة

### 1. مراقبة اللوقات (Logs)

```bash
# System logs
sudo journalctl -u chatbot -f

# Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# Application logs
tail -f logs/app.log
```

### 2. إعداد Logrotate

```bash
sudo nano /etc/logrotate.d/chatbot
```

محتوى الملف:
```
/home/ubuntu/Chatbot-E-commerce-Assistance-bot/logs/*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 ubuntu ubuntu
}
```

### 3. Backup

```bash
# إنشاء backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/home/ubuntu/backups"

mkdir -p $BACKUP_DIR

# Backup databases
cp products.json $BACKUP_DIR/products_$DATE.json
cp leads.json $BACKUP_DIR/leads_$DATE.json
cp orders.json $BACKUP_DIR/orders_$DATE.json

# Keep only last 30 days
find $BACKUP_DIR -name "*.json" -mtime +30 -delete

echo "Backup completed: $DATE"
```

### 4. Monitoring Tools

استخدم أدوات مثل:
- **PM2**: Process manager
- **New Relic**: Application monitoring
- **Datadog**: Infrastructure monitoring
- **Sentry**: Error tracking

---

## أمان التطبيق

### 1. تأمين متغيرات البيئة

```bash
# لا تضع الأسرار في git
echo ".env" >> .gitignore

# استخدم أدوات إدارة الأسرار
# AWS Secrets Manager
# HashiCorp Vault
```

### 2. تحديد معدل الطلبات (Rate Limiting)

أضف في `app.py`:
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/chat', methods=['POST'])
@limiter.limit("10 per minute")
def chat():
    # ...
```

### 3. استخدام HTTPS فقط

في `app.py`:
```python
from flask_talisman import Talisman

Talisman(app, force_https=True)
```

---

## اختبار الإنتاج

### 1. اختبار الـ Webhooks

```bash
# Test Facebook webhook
curl -X POST https://your-domain.com/webhook/facebook \
  -H "Content-Type: application/json" \
  -d '{
    "object": "page",
    "entry": [{
      "messaging": [{
        "sender": {"id": "test123"},
        "message": {"text": "مرحبا"}
      }]
    }]
  }'
```

### 2. اختبار الحمل (Load Testing)

```bash
# استخدام Apache Bench
ab -n 1000 -c 10 https://your-domain.com/

# استخدام Locust
pip install locust
locust -f load_test.py
```

---

## استكشاف الأخطاء

### مشكلة: البوت لا يستجيب
```bash
# تحقق من حالة الخدمة
sudo systemctl status chatbot

# تحقق من اللوقات
sudo journalctl -u chatbot -n 50
```

### مشكلة: Webhooks لا تعمل
1. تأكد من أن SSL مفعّل
2. تأكد من أن الـ URL صحيح
3. تحقق من الـ verify token

### مشكلة: استهلاك عالي للذاكرة
```bash
# راقب استخدام الموارد
htop

# أعد تشغيل الخدمة
sudo systemctl restart chatbot
```

---

## التحديثات

### تحديث الكود:

```bash
cd /home/ubuntu/Chatbot-E-commerce-Assistance-bot
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart chatbot
```

---

## الخلاصة

بعد إتمام هذه الخطوات، سيكون البوت:
- ✅ يعمل 24/7
- ✅ آمن ومشفر
- ✅ قابل للتوسع
- ✅ سهل الصيانة
- ✅ متصل بمنصات التواصل الاجتماعي
