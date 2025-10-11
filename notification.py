"""
Notification system for email/SMS alerts
"""
import smtplib
from email.mime.text import MIMEText

def send_email(to, subject, body, smtp_server='smtp.example.com', from_addr='noreply@yourstore.com'):
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = from_addr
    msg['To'] = to
    with smtplib.SMTP(smtp_server) as server:
        server.sendmail(from_addr, [to], msg.as_string())

## SMS integration placeholder (company does not use Twilio)
#     ...

# Example usage:
# send_email('customer@example.com', 'Order Update', 'Your order has shipped!')
