"""
Simple Example: How to use the E-commerce Chatbot
This script demonstrates basic usage of the chatbot components
"""

from chatbot_engine import ChatbotEngine
from database_handler import ProductDatabase
from lead_manager import LeadManager, LeadStage, LeadLabel
from recommendation_engine import RecommendationEngine


def example_1_basic_chat():
    """Example 1: Basic chatbot conversation"""
    print("=" * 60)
    print("Example 1: Basic Chat Conversation")
    print("=" * 60)
    
    # Initialize chatbot
    chatbot = ChatbotEngine()
    user_id = "customer001"
    
    # Conversation flow
    messages = [
        "السلام عليكم",
        "عايز تيشيرت",
        "بكام؟",
        "متوفر مقاس L؟"
    ]
    
    for message in messages:
        print(f"\n👤 Customer: {message}")
        response = chatbot.process_message(user_id, message)
        print(f"🤖 Bot: {response.get('text')[:200]}...")
        print(f"   [Type: {response.get('type')}]")


def example_2_product_search():
    """Example 2: Search and filter products"""
    print("\n" + "=" * 60)
    print("Example 2: Product Search and Filtering")
    print("=" * 60)
    
    # Initialize database
    db = ProductDatabase()
    
    # Search by keyword
    print("\n🔍 Searching for 'جينز':")
    results = db.search_products("جينز")
    for product in results:
        print(f"  - {product['name']}: {product['price']} EGP")
    
    # Filter by price range
    print("\n💰 Products between 300-500 EGP:")
    results = db.filter_by_price_range(300, 500)
    for product in results:
        print(f"  - {product['name']}: {product['price']} EGP")
    
    # Check availability
    print("\n✅ Checking stock for product TS001:")
    availability = db.check_availability("TS001", size="L")
    print(f"  {availability['message']}")


def example_3_lead_management():
    """Example 3: Track and manage customer leads"""
    print("\n" + "=" * 60)
    print("Example 3: Lead Management")
    print("=" * 60)
    
    # Initialize lead manager (use temporary file)
    lead_manager = LeadManager("example_leads.json")
    
    # Create a new lead
    print("\n📝 Creating new lead...")
    lead = lead_manager.create_lead(
        user_id="customer001",
        name="أحمد محمد",
        platform="facebook",
        source="ad"
    )
    print(f"  Created lead for: {lead['name']}")
    
    # Record interactions
    print("\n💬 Recording customer interactions...")
    lead_manager.record_interaction("customer001", "عايز تيشيرت")
    lead_manager.record_interaction("customer001", "بكام؟")
    lead_manager.record_interaction("customer001", "محتاج مقاس L")
    
    # Update stage
    print("\n📊 Updating lead stage...")
    lead_manager.update_stage("customer001", LeadStage.INTERESTED)
    lead_manager.add_label("customer001", LeadLabel.HOT)
    
    # Get lead info
    lead = lead_manager.get_lead("customer001")
    print(f"  Stage: {lead['stage']}")
    print(f"  Labels: {lead['labels']}")
    print(f"  Interactions: {lead['interaction_count']}")
    
    # Clean up
    import os
    if os.path.exists("example_leads.json"):
        os.remove("example_leads.json")


def example_4_recommendations():
    """Example 4: Get personalized recommendations"""
    print("\n" + "=" * 60)
    print("Example 4: Product Recommendations")
    print("=" * 60)
    
    db = ProductDatabase()
    rec_engine = RecommendationEngine(db, "example_interactions.json")
    user_id = "customer001"
    
    # Record user behavior
    print("\n👁️ Recording customer behavior...")
    rec_engine.record_view(user_id, "TS001")
    rec_engine.record_view(user_id, "JN002")
    rec_engine.record_search(user_id, "قميص")
    
    # Get recommendations
    print("\n🎯 Getting personalized recommendations:")
    recommendations = rec_engine.get_recommendations(user_id, limit=3)
    for i, product in enumerate(recommendations, 1):
        print(f"  {i}. {product['name']}")
        print(f"     Price: {product['price']} EGP")
        print(f"     Category: {product['category']}")
    
    # Clean up
    import os
    if os.path.exists("example_interactions.json"):
        os.remove("example_interactions.json")


def example_5_complete_workflow():
    """Example 5: Complete customer journey"""
    print("\n" + "=" * 60)
    print("Example 5: Complete Customer Journey")
    print("=" * 60)
    
    # Initialize components
    chatbot = ChatbotEngine()
    lead_manager = LeadManager("workflow_leads.json")
    user_id = "customer_journey"
    
    print("\n📱 Customer Journey Simulation:")
    
    # Step 1: Customer discovers us from ad
    print("\n1️⃣ Customer arrives from Facebook ad")
    lead_manager.create_lead(user_id, platform="facebook", source="ad")
    
    # Step 2: Initial greeting
    print("\n2️⃣ Customer sends greeting")
    response = chatbot.process_message(user_id, "مرحبا")
    lead_manager.record_interaction(user_id, "مرحبا")
    print(f"   Bot: {response['text'][:100]}...")
    
    # Step 3: Product inquiry
    print("\n3️⃣ Customer asks about products")
    response = chatbot.process_message(user_id, "عندكم إيه من التيشيرتات؟")
    lead_manager.record_interaction(user_id, "عندكم إيه من التيشيرتات؟")
    print(f"   Bot shows products...")
    
    # Step 4: Price inquiry
    print("\n4️⃣ Customer asks about price")
    response = chatbot.process_message(user_id, "التيشيرت الأبيض بكام؟")
    lead_manager.record_interaction(user_id, "التيشيرت الأبيض بكام؟")
    lead_manager.update_stage(user_id, LeadStage.INTERESTED)
    lead_manager.add_label(user_id, LeadLabel.WARM)
    print(f"   Bot: {response['text'][:100]}...")
    
    # Step 5: Availability check
    print("\n5️⃣ Customer checks availability")
    response = chatbot.process_message(user_id, "متوفر مقاس L؟")
    lead_manager.record_interaction(user_id, "متوفر مقاس L؟")
    lead_manager.update_stage(user_id, LeadStage.NEGOTIATING)
    lead_manager.add_label(user_id, LeadLabel.HOT)
    print(f"   Bot: {response['text'][:100]}...")
    
    # Step 6: Check lead status
    print("\n6️⃣ Lead Status:")
    lead = lead_manager.get_lead(user_id)
    print(f"   Stage: {lead['stage']}")
    print(f"   Labels: {lead['labels']}")
    print(f"   Total interactions: {lead['interaction_count']}")
    
    print("\n✅ Customer is ready to purchase!")
    
    # Clean up
    import os
    if os.path.exists("workflow_leads.json"):
        os.remove("workflow_leads.json")


def main():
    """Run all examples"""
    print("\n🤖 E-commerce Chatbot Examples\n")
    
    try:
        # Run examples
        example_1_basic_chat()
        example_2_product_search()
        example_3_lead_management()
        example_4_recommendations()
        example_5_complete_workflow()
        
        print("\n" + "=" * 60)
        print("✅ All examples completed successfully!")
        print("=" * 60)
        
        print("\n📚 Next Steps:")
        print("  1. Read README.md for full documentation")
        print("  2. Try test_chatbot.py for interactive testing")
        print("  3. Run app.py to start the API server")
        print("  4. Check API_DOCUMENTATION.md for API details")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
