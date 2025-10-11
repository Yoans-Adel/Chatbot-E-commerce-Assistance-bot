"""
Example Script for Testing Social Media Integrations
Demonstrates how to test Facebook, WhatsApp, and Instagram integration
"""
from social_media_integration import (
    FacebookMessengerIntegration,
    InstagramIntegration,
    WhatsAppIntegration,
    MediaHandler
)
from chatbot_engine import ChatbotEngine
from lead_manager import LeadManager
import json


def test_facebook_messenger():
    """Test Facebook Messenger integration"""
    print("\n" + "="*60)
    print("🔵 Testing Facebook Messenger Integration")
    print("="*60)
    
    # Initialize
    facebook = FacebookMessengerIntegration()
    chatbot = ChatbotEngine()
    lead_manager = LeadManager()
    
    # Simulate incoming message from Facebook
    test_message = {
        'sender': {'id': 'fb_user_123'},
        'message': {
            'text': 'عايز تيشيرت قطن'
        },
        'timestamp': '1234567890'
    }
    
    # Parse message
    parsed = facebook._parse_message(test_message)
    print(f"✅ Parsed message: {parsed}")
    
    # Create lead
    user_id = parsed['user_id']
    lead_manager.create_lead(user_id, platform='facebook', source='messenger')
    print(f"✅ Lead created: {user_id}")
    
    # Process with chatbot
    response = chatbot.process_message(user_id, parsed['text'])
    print(f"✅ Bot response: {response['text'][:100]}...")
    
    # Send response (simulated)
    facebook.send_message(user_id, response['text'])
    print("✅ Response sent")
    
    print("\n✅ Facebook Messenger test completed!")


def test_instagram():
    """Test Instagram integration"""
    print("\n" + "="*60)
    print("📸 Testing Instagram Integration")
    print("="*60)
    
    # Initialize
    instagram = InstagramIntegration()
    chatbot = ChatbotEngine()
    lead_manager = LeadManager()
    
    # Simulate incoming DM from Instagram
    test_message = {
        'sender': {'id': 'ig_user_456'},
        'message': {
            'text': 'بكام البنطلون؟'
        },
        'timestamp': '1234567890'
    }
    
    # Parse message
    parsed = instagram._parse_message(test_message)
    print(f"✅ Parsed message: {parsed}")
    
    # Create lead
    user_id = parsed['user_id']
    lead_manager.create_lead(user_id, platform='instagram', source='direct')
    print(f"✅ Lead created: {user_id}")
    
    # Process with chatbot
    response = chatbot.process_message(user_id, parsed['text'])
    print(f"✅ Bot response: {response['text'][:100]}...")
    
    # Send response (simulated)
    instagram.send_message(user_id, response['text'])
    print("✅ Response sent")
    
    print("\n✅ Instagram test completed!")


def test_whatsapp():
    """Test WhatsApp integration"""
    print("\n" + "="*60)
    print("💚 Testing WhatsApp Business Integration")
    print("="*60)
    
    # Initialize
    whatsapp = WhatsAppIntegration()
    chatbot = ChatbotEngine()
    lead_manager = LeadManager()
    
    # Test 1: Text message
    print("\n--- Test 1: Text Message ---")
    test_message = {
        'from': '+201234567890',
        'message': {
            'type': 'text',
            'text': {
                'body': 'عندك جاكيتات؟'
            }
        },
        'timestamp': '1234567890'
    }
    
    parsed = whatsapp._parse_message(test_message)
    print(f"✅ Parsed text message: {parsed}")
    
    user_id = parsed['user_id']
    lead_manager.create_lead(user_id, platform='whatsapp', source='direct')
    
    response = chatbot.process_message(user_id, parsed['text'])
    print(f"✅ Bot response: {response['text'][:100]}...")
    
    whatsapp.send_message(user_id, response['text'])
    
    # Test 2: Voice message
    print("\n--- Test 2: Voice Message ---")
    voice_message = {
        'from': '+201234567890',
        'message': {
            'type': 'audio',
            'audio': {
                'id': 'audio_123'
            }
        },
        'timestamp': '1234567891'
    }
    
    voice_parsed = whatsapp.handle_voice_message(voice_message)
    print(f"✅ Voice message handled: {voice_parsed}")
    
    # Respond to voice message
    voice_response = MediaHandler.handle_voice(voice_parsed)
    print(f"✅ Voice response: {voice_response}")
    whatsapp.send_message(user_id, voice_response)
    
    # Test 3: Image message
    print("\n--- Test 3: Image Message ---")
    image_message = {
        'from': '+201234567890',
        'message': {
            'type': 'image',
            'image': {
                'id': 'image_456',
                'caption': 'عايز حاجة زي كده'
            }
        },
        'timestamp': '1234567892'
    }
    
    image_parsed = whatsapp._parse_message(image_message)
    print(f"✅ Image message parsed: {image_parsed}")
    
    image_response = MediaHandler.handle_image(image_parsed)
    print(f"✅ Image response: {image_response}")
    whatsapp.send_message(user_id, image_response)
    
    print("\n✅ WhatsApp test completed!")


def test_lead_management():
    """Test lead management across platforms"""
    print("\n" + "="*60)
    print("📊 Testing Lead Management")
    print("="*60)
    
    lead_manager = LeadManager()
    
    # Create leads from different platforms
    platforms = [
        ('facebook', 'fb_lead_1', 'messenger'),
        ('instagram', 'ig_lead_2', 'direct'),
        ('whatsapp', '+201111111111', 'direct'),
    ]
    
    for platform, user_id, source in platforms:
        lead = lead_manager.create_lead(
            user_id=user_id,
            platform=platform,
            source=source
        )
        print(f"✅ Created {platform} lead: {user_id}")
        
        # Record some interactions
        lead_manager.record_interaction(user_id, "عايز منتج")
        lead_manager.record_interaction(user_id, "بكام؟")
    
    # Get statistics
    stats = lead_manager.get_statistics()
    print(f"\n📈 Lead Statistics:")
    print(f"   Total leads: {stats['total_leads']}")
    print(f"   By platform: {json.dumps(stats['by_platform'], indent=4, ensure_ascii=False)}")
    print(f"   By stage: {json.dumps(stats['by_stage'], indent=4, ensure_ascii=False)}")
    
    print("\n✅ Lead management test completed!")


def test_media_handler():
    """Test media handler for different types of media"""
    print("\n" + "="*60)
    print("📁 Testing Media Handler")
    print("="*60)
    
    # Test image handling
    image_data = {'type': 'image', 'id': 'img_123'}
    image_response = MediaHandler.handle_image(image_data)
    print(f"✅ Image handler: {image_response}")
    
    # Test voice handling
    voice_data = {'type': 'audio', 'id': 'audio_456'}
    voice_response = MediaHandler.handle_voice(voice_data)
    print(f"✅ Voice handler: {voice_response}")
    
    # Test screenshot handling
    screenshot_data = {'type': 'image', 'id': 'screenshot_789'}
    screenshot_response = MediaHandler.handle_screenshot(screenshot_data)
    print(f"✅ Screenshot handler: {screenshot_response}")
    
    print("\n✅ Media handler test completed!")


def main():
    """Run all tests"""
    print("\n" + "🤖 E-commerce Chatbot Social Media Integration Tests")
    print("=" * 60)
    
    try:
        # Run tests
        test_facebook_messenger()
        test_instagram()
        test_whatsapp()
        test_media_handler()
        test_lead_management()
        
        print("\n" + "="*60)
        print("✅ All tests completed successfully!")
        print("="*60)
        
        print("\n📝 Next Steps:")
        print("1. Configure API keys in .env file")
        print("2. Deploy webhook endpoints")
        print("3. Test with real messages from social media platforms")
        print("4. Monitor leads in Lead Center")
        print("\nSee SOCIAL_MEDIA_TESTING.md for detailed testing guide.")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
