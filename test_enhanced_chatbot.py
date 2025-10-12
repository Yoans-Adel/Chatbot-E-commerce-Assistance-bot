"""
Test script for Enhanced Egyptian Chatbot with BWW API
"""
from enhanced_chatbot_engine import enhanced_chatbot
from bww_api_client import bww_client

def test_api_connection():
    """Test BWW API connection"""
    print("🔗 Testing BWW API Connection...")
    try:
        result = bww_client.filter_products(page=1, page_size=3)
        products = result.get('data', {}).get('products', [])
        print(f"✅ API Working! Found {len(products)} products")
        for i, product in enumerate(products, 1):
            print(f"   {i}. {product['name']} - {product['final_price']} جنيه")
        return True
    except Exception as e:
        print(f"❌ API Error: {e}")
        return False


def test_intent_detection():
    """Test Egyptian intent detection"""
    print("\n🧠 Testing Intent Detection...")
    
    test_cases = [
        "السلام عليكم",
        "عايز تيشيرت قطن أبيض",
        "بكام البنطلون؟",
        "التوصيل بكام؟",
        "طلبي فين؟",
        "شكراً ليك"
    ]
    
    for message in test_cases:
        response = enhanced_chatbot.process_message("test_user", message)
        print(f"\n📝 Message: {message}")
        print(f"🎯 Intent: {response['type']}")
        print(f"💬 Response: {response['text'][:100]}...")


def test_product_search():
    """Test product search with Egyptian queries"""
    print("\n🔍 Testing Product Search...")
    
    test_queries = [
        "تيشيرت رجالي",
        "بنطلون قطن",
        "فستان أطفال",
        "عايز جاكيت أسود",
    ]
    
    for query in test_queries:
        print(f"\n🔎 Query: {query}")
        response = enhanced_chatbot.process_message("test_user", query)
        print(f"📦 Found products: {response.get('type')}")
        if 'products' in response:
            print(f"   Total: {len(response['products'])} products")


if __name__ == "__main__":
    print("=" * 60)
    print("🤖 Enhanced Egyptian Chatbot - Test Suite")
    print("=" * 60)
    
    # Test 1: API Connection
    api_ok = test_api_connection()
    
    if api_ok:
        # Test 2: Intent Detection
        test_intent_detection()
        
        # Test 3: Product Search
        test_product_search()
    
    print("\n" + "=" * 60)
    print("✅ Tests Complete!")
    print("=" * 60)
