"""
Test script to demonstrate chatbot functionality
Run this to test the chatbot without setting up webhooks
"""
from chatbot_engine import ChatbotEngine
from database_handler import ProductDatabase
from lead_manager import LeadManager, LeadStage, LeadLabel
from recommendation_engine import RecommendationEngine
from order_tracker import OrderTracker, OrderStatus

def test_basic_chat():
    """Test basic chatbot functionality"""
    print("=" * 60)
    print("Testing Basic Chat Functionality")
    print("=" * 60)
    
    chatbot = ChatbotEngine()
    
    test_cases = [
        ("user1", "السلام عليكم"),
        ("user1", "بكام التيشيرت؟"),
        ("user1", "عايز أشوف المنتجات"),
        ("user2", "بنطلون جينز"),
        ("user2", "متوفر مقاس 32؟"),
        ("user3", "قارن بين التيشيرت والقميص"),
        ("user4", "طرق الدفع"),
        ("user5", "التوصيل كام يوم؟"),
    ]
    
    for user_id, message in test_cases:
        print(f"\n👤 User {user_id}: {message}")
        response = chatbot.process_message(user_id, message)
        print(f"🤖 Bot: {response.get('text', 'No response')[:200]}...")
        print(f"📊 Type: {response.get('type')}")


def test_product_search():
    """Test product search functionality"""
    print("\n" + "=" * 60)
    print("Testing Product Search")
    print("=" * 60)
    
    db = ProductDatabase()
    
    # Test search
    print("\n🔍 Searching for 'جينز':")
    results = db.search_products("جينز")
    for product in results:
        print(f"  - {product.get('name')}: {product.get('price')} جنيه")
    
    # Test filter by category
    print("\n📂 Filtering by category 'T-shirts':")
    results = db.filter_by_category("T-shirts")
    for product in results:
        print(f"  - {product.get('name')}: {product.get('price')} جنيه")
    
    # Test filter by price
    print("\n💰 Filtering by price range (300-500):")
    results = db.filter_by_price_range(300, 500)
    for product in results:
        print(f"  - {product.get('name')}: {product.get('price')} جنيه")
    
    # Test availability check
    print("\n✅ Checking availability for TS001:")
    availability = db.check_availability("TS001")
    print(f"  {availability.get('message')}")
    print(f"  Available sizes: {availability.get('available_sizes')}")


def test_lead_management():
    """Test lead management functionality"""
    print("\n" + "=" * 60)
    print("Testing Lead Management")
    print("=" * 60)
    
    lead_manager = LeadManager("test_leads.json")
    
    # Create leads
    print("\n📝 Creating leads...")
    lead_manager.create_lead("user1", name="أحمد", platform="facebook", source="ad")
    lead_manager.create_lead("user2", name="فاطمة", platform="instagram", source="comment")
    lead_manager.create_lead("user3", name="محمد", platform="whatsapp", source="direct")
    
    # Record interactions
    print("💬 Recording interactions...")
    for i in range(3):
        lead_manager.record_interaction("user1", f"Message {i+1}")
    
    # Update stages and labels
    print("🏷️ Updating stages and labels...")
    lead_manager.update_stage("user1", LeadStage.INTERESTED)
    lead_manager.add_label("user1", LeadLabel.HOT)
    lead_manager.add_label("user2", LeadLabel.WARM)
    
    # Get statistics
    print("\n📊 Lead Statistics:")
    stats = lead_manager.get_statistics()
    print(f"  Total leads: {stats['total_leads']}")
    print(f"  By stage: {stats['by_stage']}")
    print(f"  By label: {stats['by_label']}")
    print(f"  By platform: {stats['by_platform']}")
    
    # Clean up test file
    import os
    if os.path.exists("test_leads.json"):
        os.remove("test_leads.json")


def test_recommendations():
    """Test recommendation engine"""
    print("\n" + "=" * 60)
    print("Testing Recommendation Engine")
    print("=" * 60)
    
    db = ProductDatabase()
    rec_engine = RecommendationEngine(db, "test_interactions.json")
    
    # Record some views
    print("\n👁️ Recording product views...")
    rec_engine.record_view("user1", "TS001")
    rec_engine.record_view("user1", "JN002")
    rec_engine.record_search("user1", "قميص")
    
    # Get recommendations
    print("\n🎯 Getting recommendations for user1:")
    recommendations = rec_engine.get_recommendations("user1", limit=3)
    for i, product in enumerate(recommendations, 1):
        print(f"  {i}. {product.get('name')}: {product.get('price')} جنيه")
    
    # Clean up test file
    import os
    if os.path.exists("test_interactions.json"):
        os.remove("test_interactions.json")


def test_order_tracking():
    """Test order tracking functionality"""
    print("\n" + "=" * 60)
    print("Testing Order Tracking")
    print("=" * 60)
    
    tracker = OrderTracker("test_orders.json")
    
    # Create order
    print("\n📦 Creating new order...")
    items = [
        {
            "product_id": "TS001",
            "name": "تيشيرت قطن أبيض",
            "quantity": 2,
            "size": "L",
            "price": 350
        },
        {
            "product_id": "JN002",
            "name": "بنطلون جينز أزرق",
            "quantity": 1,
            "size": "32",
            "price": 600
        }
    ]
    
    customer_info = {
        "name": "أحمد محمد",
        "phone": "01234567890",
        "address": "القاهرة، مصر"
    }
    
    order = tracker.create_order("user1", items, customer_info)
    order_id = order['order_id']
    print(f"✅ Order created: {order_id}")
    print(f"💰 Total: {order['total']} جنيه")
    
    # Update order status
    print("\n🔄 Updating order status...")
    tracker.update_order_status(order_id, OrderStatus.CONFIRMED)
    tracker.update_order_status(order_id, OrderStatus.SHIPPED)
    
    # Get tracking info
    print("\n📍 Tracking information:")
    tracking_info = tracker.get_order_tracking_info(order_id)
    print(tracking_info)
    
    # Clean up test file
    import os
    if os.path.exists("test_orders.json"):
        os.remove("test_orders.json")


def interactive_demo():
    """Interactive chatbot demo"""
    print("\n" + "=" * 60)
    print("Interactive Chatbot Demo")
    print("Type 'exit' to quit")
    print("=" * 60)
    
    chatbot = ChatbotEngine()
    user_id = "demo_user"
    
    while True:
        try:
            message = input("\n👤 You: ").strip()
            
            if message.lower() in ['exit', 'quit', 'خروج']:
                print("👋 وداعاً! شكراً لاستخدامك البوت")
                break
            
            if not message:
                continue
            
            response = chatbot.process_message(user_id, message)
            print(f"\n🤖 Bot: {response.get('text')}")
            
        except KeyboardInterrupt:
            print("\n\n👋 وداعاً!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")


def main():
    """Run all tests"""
    print("\n🤖 E-commerce Chatbot Test Suite 🛍️")
    print("=" * 60)
    
    try:
        test_basic_chat()
        test_product_search()
        test_lead_management()
        test_recommendations()
        test_order_tracking()
        
        print("\n" + "=" * 60)
        print("✅ All tests completed successfully!")
        print("=" * 60)
        
        # Ask if user wants to try interactive demo
        print("\nWould you like to try the interactive demo? (y/n)")
        choice = input().strip().lower()
        
        if choice in ['y', 'yes', 'نعم']:
            interactive_demo()
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
