"""
Social Media Integration Framework
Handles integration with Facebook Messenger, Instagram, and WhatsApp
"""
from typing import Dict, Optional, Callable
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

# Import speech-to-text if available
try:
    from speech_to_text import get_speech_handler
    SPEECH_TO_TEXT_AVAILABLE = True
except ImportError:
    SPEECH_TO_TEXT_AVAILABLE = False
    print("Warning: speech_to_text module not available")


class MessageSource:
    """Message source types"""
    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"
    WHATSAPP = "whatsapp"
    COMMENT = "comment"
    AD = "ad"
    DIRECT = "direct"


class SocialMediaIntegration:
    """Base class for social media platform integration"""
    
    def __init__(self, platform: str):
        """
        Initialize social media integration
        
        Args:
            platform: Platform name (facebook, instagram, whatsapp)
        """
        self.platform = platform
        self.message_handlers = []
    
    def register_handler(self, handler: Callable):
        """
        Register a message handler
        
        Args:
            handler: Callback function to handle messages
        """
        self.message_handlers.append(handler)
    
    def process_incoming_message(self, message_data: Dict) -> Dict:
        """
        Process incoming message
        
        Args:
            message_data: Raw message data from platform
            
        Returns:
            Processed message dictionary
        """
        processed = self._parse_message(message_data)
        
        # Call all registered handlers
        responses = []
        for handler in self.message_handlers:
            response = handler(processed)
            if response:
                responses.append(response)
        
        return {
            'platform': self.platform,
            'processed_message': processed,
            'responses': responses
        }
    
    def _parse_message(self, message_data: Dict) -> Dict:
        """
        Parse platform-specific message format
        
        Args:
            message_data: Raw message data
            
        Returns:
            Standardized message format
        """
        # To be implemented by platform-specific classes
        raise NotImplementedError
    
    def send_message(self, recipient_id: str, message: str, 
                    attachments: list = None) -> bool:
        """
        Send message to user
        
        Args:
            recipient_id: Recipient identifier
            message: Message text
            attachments: Optional attachments (images, etc.)
            
        Returns:
            Success status
        """
        # To be implemented by platform-specific classes
        raise NotImplementedError


class FacebookMessengerIntegration(SocialMediaIntegration):
    """Facebook Messenger integration"""
    
    def __init__(self):
        super().__init__(MessageSource.FACEBOOK)
        self.page_access_token = os.getenv('FACEBOOK_PAGE_ACCESS_TOKEN')
        self.verify_token = os.getenv('FACEBOOK_VERIFY_TOKEN')
    
    def _parse_message(self, message_data: Dict) -> Dict:
        """Parse Facebook Messenger message"""
        return {
            'platform': self.platform,
            'user_id': message_data.get('sender', {}).get('id'),
            'message_id': message_data.get('message', {}).get('mid'),
            'text': message_data.get('message', {}).get('text', ''),
            'timestamp': message_data.get('timestamp'),
            'attachments': message_data.get('message', {}).get('attachments', []),
            'source': MessageSource.FACEBOOK
        }
    
    def send_message(self, recipient_id: str, message: str, 
                    attachments: list = None) -> bool:
        """
        Send message via Facebook Messenger
        
        Args:
            recipient_id: Facebook user ID
            message: Message text
            attachments: Optional attachments
            
        Returns:
            Success status
        """
        # Implementation would use Facebook Graph API
        print(f"[Facebook Messenger] Sending to {recipient_id}: {message}")
        return True
    
    def verify_webhook(self, mode: str, token: str, challenge: str) -> Optional[str]:
        """
        Verify webhook for Facebook
        
        Args:
            mode: Verification mode
            token: Verification token
            challenge: Challenge string
            
        Returns:
            Challenge string if verified, None otherwise
        """
        if mode == 'subscribe' and token == self.verify_token:
            return challenge
        return None


class InstagramIntegration(SocialMediaIntegration):
    """Instagram integration"""
    
    def __init__(self):
        super().__init__(MessageSource.INSTAGRAM)
        self.access_token = os.getenv('INSTAGRAM_ACCESS_TOKEN')
    
    def _parse_message(self, message_data: Dict) -> Dict:
        """Parse Instagram message"""
        return {
            'platform': self.platform,
            'user_id': message_data.get('sender', {}).get('id'),
            'message_id': message_data.get('message', {}).get('mid'),
            'text': message_data.get('message', {}).get('text', ''),
            'timestamp': message_data.get('timestamp'),
            'attachments': message_data.get('message', {}).get('attachments', []),
            'source': MessageSource.INSTAGRAM
        }
    
    def send_message(self, recipient_id: str, message: str, 
                    attachments: list = None) -> bool:
        """
        Send message via Instagram
        
        Args:
            recipient_id: Instagram user ID
            message: Message text
            attachments: Optional attachments
            
        Returns:
            Success status
        """
        # Implementation would use Instagram Graph API
        print(f"[Instagram] Sending to {recipient_id}: {message}")
        return True
    
    def handle_comment(self, comment_data: Dict) -> Dict:
        """
        Handle Instagram comment and convert to message
        
        Args:
            comment_data: Comment data
            
        Returns:
            Processed comment as message
        """
        return {
            'platform': self.platform,
            'user_id': comment_data.get('from', {}).get('id'),
            'comment_id': comment_data.get('id'),
            'text': comment_data.get('text', ''),
            'timestamp': comment_data.get('timestamp'),
            'source': MessageSource.COMMENT,
            'post_id': comment_data.get('post_id')
        }


class WhatsAppIntegration(SocialMediaIntegration):
    """WhatsApp Business API integration"""
    
    def __init__(self):
        super().__init__(MessageSource.WHATSAPP)
        self.phone_number_id = os.getenv('WHATSAPP_PHONE_NUMBER_ID')
        self.access_token = os.getenv('WHATSAPP_ACCESS_TOKEN')
    
    def _parse_message(self, message_data: Dict) -> Dict:
        """Parse WhatsApp message"""
        message = message_data.get('entry', [{}])[0].get('changes', [{}])[0].get('value', {}).get('messages', [{}])[0]
        
        return {
            'platform': self.platform,
            'user_id': message.get('from'),
            'message_id': message.get('id'),
            'text': message.get('text', {}).get('body', ''),
            'timestamp': message.get('timestamp'),
            'message_type': message.get('type'),  # text, image, audio, video, document
            'attachments': self._parse_whatsapp_media(message),
            'source': MessageSource.WHATSAPP
        }
    
    def _parse_whatsapp_media(self, message: Dict) -> list:
        """Parse WhatsApp media attachments"""
        attachments = []
        msg_type = message.get('type')
        
        if msg_type == 'image':
            attachments.append({
                'type': 'image',
                'id': message.get('image', {}).get('id'),
                'caption': message.get('image', {}).get('caption', '')
            })
        elif msg_type == 'audio':
            attachments.append({
                'type': 'audio',
                'id': message.get('audio', {}).get('id')
            })
        elif msg_type == 'video':
            attachments.append({
                'type': 'video',
                'id': message.get('video', {}).get('id'),
                'caption': message.get('video', {}).get('caption', '')
            })
        elif msg_type == 'document':
            attachments.append({
                'type': 'document',
                'id': message.get('document', {}).get('id'),
                'filename': message.get('document', {}).get('filename', '')
            })
        
        return attachments
    
    def send_message(self, recipient_id: str, message: str, 
                    attachments: list = None) -> bool:
        """
        Send message via WhatsApp
        
        Args:
            recipient_id: WhatsApp phone number
            message: Message text
            attachments: Optional attachments
            
        Returns:
            Success status
        """
        # Implementation would use WhatsApp Business API
        print(f"[WhatsApp] Sending to {recipient_id}: {message}")
        return True
    
    def handle_voice_message(self, message_data: Dict) -> Dict:
        """
        Handle voice message with optional speech-to-text
        
        Args:
            message_data: Voice message data
            
        Returns:
            Processed voice message info
        """
        result = {
            'platform': self.platform,
            'user_id': message_data.get('from'),
            'message_type': 'voice',
            'audio_id': message_data.get('audio', {}).get('id'),
            'timestamp': message_data.get('timestamp'),
        }
        
        # Try to transcribe if speech-to-text is available
        if SPEECH_TO_TEXT_AVAILABLE:
            try:
                # In production, you would download the audio file first
                # and then transcribe it
                result['note'] = 'رسالة صوتية - جاري معالجتها...'
                result['transcription_available'] = True
            except Exception as e:
                result['note'] = f'رسالة صوتية - خطأ في المعالجة: {str(e)}'
                result['transcription_available'] = False
        else:
            result['note'] = 'رسالة صوتية - يحتاج معالجة يدوية أو تحويل لنص'
            result['transcription_available'] = False
        
        return result


class MediaHandler:
    """Handles different types of media messages"""
    
    @staticmethod
    def handle_image(image_data: Dict) -> str:
        """
        Handle image message
        
        Args:
            image_data: Image data
            
        Returns:
            Response message
        """
        return "شكراً على الصورة! 📸\nممكن تكتبلي تفاصيل أكتر عن اللي محتاجه؟"
    
    @staticmethod
    def handle_voice(voice_data: Dict) -> str:
        """
        Handle voice message with optional transcription
        
        Args:
            voice_data: Voice data
            
        Returns:
            Response message
        """
        # If speech-to-text is available, attempt transcription
        if SPEECH_TO_TEXT_AVAILABLE:
            try:
                # In production, download and transcribe the audio
                return "استلمت الرسالة الصوتية! 🎤\nجاري تحويلها لنص..."
            except Exception:
                pass
        
        return "استلمت الرسالة الصوتية! 🎤\nبس للأسف مش قادر أسمعها دلوقتي.\nممكن تكتبلي الرسالة؟"
    
    @staticmethod
    def handle_screenshot(image_data: Dict) -> str:
        """
        Handle screenshot
        
        Args:
            image_data: Screenshot data
            
        Returns:
            Response message
        """
        return "شكراً على السكرين شوت! 📱\nممكن تكتبلي تفاصيل المنتج اللي محتاجه؟"
