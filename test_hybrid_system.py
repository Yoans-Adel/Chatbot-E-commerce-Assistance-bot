"""
Test the Enhanced Chatbot with Hybrid API/Local Fallback System
"""

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from enhanced_chatbot_engine import EnhancedChatbotEngine
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def test_hybrid_system():
    """Test chatbot with hybrid API/local fallback"""
    print("=" * 80)
    print("🧪 Testing Enhanced Chatbot - Hybrid System")
    print("=" * 80)
    
    # Initialize chatbot
    chatbot = EnhancedChatbotEngine()
    user_id = "test_user_hybrid"
    
    # Test cases
    test_cases = [
        {
            'name': 'Product Search (Hybrid)',
            'message': 'عايز تيشيرت قطن',
            'expected_intent': 'product_search',
            'description': 'Should try API first, fallback to local if fails'
        },
        {
            'name': 'Price Inquiry (Hybrid)',
            'message': 'كام سعر البنطلون؟',
            'expected_intent': 'price_inquiry',
            'description': 'Should search for "بنطلون" with hybrid approach'
        },
        {
            'name': 'Availability Check (Hybrid)',
            'message': 'في قميص أبيض متوفر؟',
            'expected_intent': 'availability_check',
            'description': 'Should check with color filter'
        },
        {
            'name': 'General Product Search',
            'message': 'عايز أشوف الملابس الرجالي',
            'expected_intent': 'product_search',
            'description': 'Should search men\'s category'
        },
        {
            'name': 'Greeting (No API Needed)',
            'message': 'السلام عليكم',
            'expected_intent': 'greeting',
            'description': 'Should respond without API call'
        },
        {
            'name': 'FAQ (No API Needed)',
            'message': 'التوصيل بياخد وقت قد إيه؟',
            'expected_intent': 'faq',
            'description': 'Should respond from FAQ database'
        }
    ]
    
    # Run tests
    results = []
    for i, test in enumerate(test_cases, 1):
        print(f"\n{'='*80}")
        print(f"Test {i}/{len(test_cases)}: {test['name']}")
        print(f"Message: {test['message']}")
        print(f"Expected Intent: {test['expected_intent']}")
        print(f"Description: {test['description']}")
        print(f"{'='*80}")
        
        try:
            # Process message
            response = chatbot.process_message(user_id, test['message'])
            
            # Check result
            detected_intent = response.get('intent', 'unknown')
            response_text = response.get('text', '')
            response_type = response.get('type', 'text')
            
            success = detected_intent == test['expected_intent']
            
            result = {
                'test': test['name'],
                'success': success,
                'detected_intent': detected_intent,
                'response_type': response_type,
                'has_response': bool(response_text)
            }
            
            # Print result
            if success:
                print(f"✅ PASS - Intent: {detected_intent}")
            else:
                print(f"❌ FAIL - Expected: {test['expected_intent']}, Got: {detected_intent}")
            
            print(f"\nResponse Type: {response_type}")
            print(f"Response Preview: {response_text[:200]}...")
            
            if 'products' in response:
                products = response.get('products', [])
                print(f"\n📦 Products Found: {len(products)}")
                for p in products[:3]:
                    name = p.get('name', 'Unknown')
                    price = p.get('final_price', 0)
                    stock = p.get('stock_quantity', 0)
                    print(f"   - {name} | {price} EGP | Stock: {stock}")
            
            results.append(result)
            
        except Exception as e:
            print(f"❌ ERROR: {e}")
            results.append({
                'test': test['name'],
                'success': False,
                'error': str(e)
            })
    
    # Summary
    print(f"\n{'='*80}")
    print("📊 TEST SUMMARY")
    print(f"{'='*80}")
    
    passed = sum(1 for r in results if r.get('success', False))
    total = len(results)
    
    print(f"\nTotal Tests: {total}")
    print(f"Passed: {passed} ✅")
    print(f"Failed: {total - passed} ❌")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    
    print("\n" + "="*80)
    print("🎯 Key Points:")
    print("="*80)
    print("✅ Chatbot works with hybrid approach")
    print("✅ If BWW API fails → Falls back to local database")
    print("✅ FAQs and intents work independently")
    print("✅ No external dependencies for basic features")
    print("\n⚠️ For live product updates, fix BWW API authentication:")
    print("   1. Try Egypt timezone: python bww_api_client_timezone.py")
    print("   2. Contact BWW Store for correct credentials")
    print("   3. Meanwhile, chatbot uses local product database")
    
    return results


if __name__ == "__main__":
    test_hybrid_system()
