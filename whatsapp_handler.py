"""
WhatsApp Business API Integration for BWW Store
Handles sending/receiving messages via WhatsApp Cloud API
"""
import requests
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)


class WhatsAppHandler:
    """Handle WhatsApp Business API integration"""
    
    def __init__(self, phone_number_id: str, access_token: str):
        """
        Initialize WhatsApp handler
        
        Args:
            phone_number_id: WhatsApp Business Phone Number ID
            access_token: WhatsApp Cloud API access token
        """
        self.phone_number_id = phone_number_id
        self.access_token = access_token
        self.api_url = f"https://graph.facebook.com/v18.0/{phone_number_id}/messages"
        self.headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        # Message templates for different scenarios
        self.templates = {
            'order_confirmation': {
                'name': 'order_confirmation',
                'language': 'ar',
            },
            'order_shipped': {
                'name': 'order_shipped',
                'language': 'ar',
            },
            'order_delivered': {
                'name': 'order_delivered',
                'language': 'ar',
            }
        }
    
    def send_text_message(self, to: str, message: str) -> Dict:
        """
        Send a text message via WhatsApp
        
        Args:
            to: Recipient phone number (international format)
            message: Message text to send
            
        Returns:
            Response from WhatsApp API
        """
        try:
            payload = {
                "messaging_product": "whatsapp",
                "recipient_type": "individual",
                "to": to,
                "type": "text",
                "text": {
                    "preview_url": False,
                    "body": message
                }
            }
            
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                logger.info(f"✅ WhatsApp message sent to {to}")
                return {
                    'success': True,
                    'data': response.json()
                }
            else:
                logger.error(f"❌ WhatsApp send failed: {response.status_code} - {response.text}")
                return {
                    'success': False,
                    'error': response.text
                }
                
        except Exception as e:
            logger.error(f"❌ WhatsApp send error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def send_template_message(self, to: str, template_name: str, 
                            language: str = 'ar', 
                            parameters: Optional[List[str]] = None) -> Dict:
        """
        Send a template message via WhatsApp
        
        Args:
            to: Recipient phone number
            template_name: Name of the approved template
            language: Template language code (default: 'ar')
            parameters: List of parameter values for template
            
        Returns:
            Response from WhatsApp API
        """
        try:
            payload = {
                "messaging_product": "whatsapp",
                "recipient_type": "individual",
                "to": to,
                "type": "template",
                "template": {
                    "name": template_name,
                    "language": {
                        "code": language
                    }
                }
            }
            
            # Add parameters if provided
            if parameters:
                payload["template"]["components"] = [
                    {
                        "type": "body",
                        "parameters": [
                            {"type": "text", "text": param} 
                            for param in parameters
                        ]
                    }
                ]
            
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                logger.info(f"✅ WhatsApp template sent to {to}: {template_name}")
                return {
                    'success': True,
                    'data': response.json()
                }
            else:
                logger.error(f"❌ WhatsApp template failed: {response.status_code}")
                return {
                    'success': False,
                    'error': response.text
                }
                
        except Exception as e:
            logger.error(f"❌ WhatsApp template error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def send_order_confirmation(self, to: str, order_id: str, 
                               total: float, items_count: int) -> Dict:
        """
        Send order confirmation message
        
        Args:
            to: Customer phone number
            order_id: Order ID
            total: Total order amount
            items_count: Number of items
            
        Returns:
            API response
        """
        message = f"""
🎉 **تم تأكيد طلبك بنجاح!**

رقم الطلب: {order_id}
عدد المنتجات: {items_count}
الإجمالي: {total} جنيه

📦 سيتم شحن طلبك خلال 1-2 يوم عمل
🔔 هنبعتلك رسالة لما يتم الشحن

شكراً لتعاملك مع BWW Store! 💙
        """.strip()
        
        return self.send_text_message(to, message)
    
    def send_tracking_update(self, to: str, order_id: str, 
                           tracking_number: str, status: str) -> Dict:
        """
        Send order tracking update
        
        Args:
            to: Customer phone number
            order_id: Order ID
            tracking_number: Shipping tracking number
            status: Current status
            
        Returns:
            API response
        """
        status_emoji = {
            'processing': '⏳',
            'shipped': '🚚',
            'out_for_delivery': '📍',
            'delivered': '✅'
        }
        
        status_ar = {
            'processing': 'جاري التجهيز',
            'shipped': 'تم الشحن',
            'out_for_delivery': 'في طريقه للتوصيل',
            'delivered': 'تم التوصيل'
        }
        
        emoji = status_emoji.get(status, '📦')
        status_text = status_ar.get(status, status)
        
        message = f"""
{emoji} **تحديث حالة طلبك**

رقم الطلب: {order_id}
رقم الشحنة: {tracking_number}
الحالة: {status_text}

تابع طلبك على: https://bww-store.com/track/{order_id}

أي استفسار؟ تواصل معانا على الواتساب 💬
        """.strip()
        
        return self.send_text_message(to, message)
    
    def send_product_recommendation(self, to: str, customer_name: str, 
                                   products: List[Dict]) -> Dict:
        """
        Send personalized product recommendations
        
        Args:
            to: Customer phone number
            customer_name: Customer name
            products: List of recommended products
            
        Returns:
            API response
        """
        products_text = "\n\n".join([
            f"🔹 **{p['name']}**\n"
            f"   السعر: {p['price']} جنيه\n"
            f"   رابط: {p.get('url', 'https://bww-store.com')}"
            for p in products[:3]  # Max 3 products
        ])
        
        message = f"""
👋 أهلاً {customer_name}!

عندنا منتجات جديدة نفتكر إنها هتعجبك:

{products_text}

شوف المزيد على موقعنا: https://bww-store.com

BWW Store - أسلوبك، اختيارنا 💙
        """.strip()
        
        return self.send_text_message(to, message)
    
    def parse_webhook(self, webhook_data: Dict) -> Optional[Dict]:
        """
        Parse incoming WhatsApp webhook data
        
        Args:
            webhook_data: Raw webhook JSON data
            
        Returns:
            Parsed message data or None
        """
        try:
            entry = webhook_data.get('entry', [{}])[0]
            changes = entry.get('changes', [{}])[0]
            value = changes.get('value', {})
            
            # Get message data
            messages = value.get('messages', [])
            if not messages:
                return None
            
            message = messages[0]
            
            return {
                'from': message.get('from'),
                'id': message.get('id'),
                'timestamp': message.get('timestamp'),
                'type': message.get('type'),
                'text': message.get('text', {}).get('body', ''),
                'name': value.get('contacts', [{}])[0].get('profile', {}).get('name', '')
            }
            
        except Exception as e:
            logger.error(f"❌ Webhook parse error: {str(e)}")
            return None
    
    def verify_webhook(self, mode: str, token: str, challenge: str, 
                      verify_token: str = "bww_webhook_token") -> Optional[str]:
        """
        Verify WhatsApp webhook
        
        Args:
            mode: Webhook mode
            token: Verification token
            challenge: Challenge string
            verify_token: Expected verification token
            
        Returns:
            Challenge string if valid, None otherwise
        """
        if mode == "subscribe" and token == verify_token:
            logger.info("✅ WhatsApp webhook verified")
            return challenge
        else:
            logger.warning("❌ WhatsApp webhook verification failed")
            return None


# Create singleton instance with credentials
whatsapp_handler = WhatsAppHandler(
    phone_number_id="767028226502871",
    access_token="EAASnfjXSEE4BPkM8amSO8vlO6TpcbA7CZCbwkp8bmdVxjKro9coYaJG14X3NUCP1siNf7UD4JbZBmpay1ZBMQ40yrtKoF7oVtkmrATNIFTvPqZClp1OpwrfolOVyZAXSn7igfZBmuLgnNWHMYWDxNow2pZBkEQo0t6gvHKq7lZCGqQsIOuRBAIgP23sMZAbEQsvZCIIVMHXIONkzweCFchNxYPmDN2LP0rY4IewAwMrw4ZBZBrJRyWM2nWHgxBxMrP0oZBlEZD"
)


if __name__ == "__main__":
    # Test sending a message
    test_phone = "201234567890"  # Replace with actual number
    
    # Test text message
    result = whatsapp_handler.send_text_message(
        test_phone,
        "مرحباً! هذه رسالة تجريبية من BWW Store 🛍️"
    )
    print(f"Text message result: {result}")
    
    # Test order confirmation
    result = whatsapp_handler.send_order_confirmation(
        test_phone,
        order_id="ORD-2024-001",
        total=1250.00,
        items_count=3
    )
    print(f"Order confirmation result: {result}")
