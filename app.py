"""
Flask API Server for E-commerce Chatbot
Provides REST API endpoints for chatbot integration
"""
from flask import Flask, request, jsonify
from chatbot_engine import ChatbotEngine
from lead_manager import LeadManager
from recommendation_engine import RecommendationEngine
from order_tracker import OrderTracker
from social_media_integration import (
    FacebookMessengerIntegration, InstagramIntegration, 
    WhatsAppIntegration, MediaHandler
)
from database_handler import ProductDatabase
from dashboard import admin_bp
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'default-secret-key')  # Add secret key for sessions

# Register the admin blueprint
app.register_blueprint(admin_bp)

# Initialize components

# Initialize components
db = ProductDatabase()
chatbot = ChatbotEngine()
lead_manager = LeadManager()
recommendation_engine = RecommendationEngine(db)
order_tracker = OrderTracker()

# Initialize social media integrations
facebook = FacebookMessengerIntegration()
instagram = InstagramIntegration()
whatsapp = WhatsAppIntegration()


@app.route('/', methods=['GET'])
def home():
    """Home endpoint"""
    return jsonify({
        'status': 'active',
        'service': 'E-commerce Chatbot API',
        'version': '1.0.0'
    })


@app.route('/chat', methods=['POST'])
def chat():
    """
    Chat endpoint for direct messaging
    
    Expected JSON:
    {
        "user_id": "user123",
        "message": "بكام التيشيرت؟",
        "platform": "facebook"  # optional
    }
    """
    data = request.get_json()
    
    user_id = data.get('user_id')
    message = data.get('message')
    platform = data.get('platform', 'direct')
    
    if not user_id or not message:
        return jsonify({'error': 'user_id and message are required'}), 400
    
    # Record interaction
    lead_manager.record_interaction(user_id, message)
    
    # Process message
    response = chatbot.process_message(user_id, message)
    
    # Record product views if applicable
    if response.get('type') == 'products':
        for product in response.get('products', []):
            recommendation_engine.record_view(user_id, product.get('product_id'))
    
    return jsonify({
        'user_id': user_id,
        'response': response,
        'platform': platform
    })


@app.route('/webhook/facebook', methods=['GET', 'POST'])
def facebook_webhook():
    """Facebook Messenger webhook"""
    if request.method == 'GET':
        # Webhook verification
        mode = request.args.get('hub.mode')
        token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')
        
        verified = facebook.verify_webhook(mode, token, challenge)
        if verified:
            return verified, 200
        return 'Verification failed', 403
    
    elif request.method == 'POST':
        # Handle incoming message
        data = request.get_json()
        
        for entry in data.get('entry', []):
            for messaging_event in entry.get('messaging', []):
                if messaging_event.get('message'):
                    sender_id = messaging_event['sender']['id']
                    message_text = messaging_event['message'].get('text', '')
                    
                    # Record lead
                    lead_manager.create_lead(sender_id, platform='facebook', source='messenger')
                    lead_manager.record_interaction(sender_id, message_text)
                    
                    # Process message
                    response = chatbot.process_message(sender_id, message_text)
                    
                    # Send response
                    facebook.send_message(sender_id, response.get('text', ''))
        
        return 'OK', 200


@app.route('/webhook/instagram', methods=['GET', 'POST'])
def instagram_webhook():
    """Instagram webhook"""
    if request.method == 'GET':
        # Webhook verification (similar to Facebook)
        mode = request.args.get('hub.mode')
        token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')
        
        if mode == 'subscribe' and token == os.getenv('FACEBOOK_VERIFY_TOKEN'):
            return challenge, 200
        return 'Verification failed', 403
    
    elif request.method == 'POST':
        data = request.get_json()
        
        # Handle Instagram messages and comments
        for entry in data.get('entry', []):
            for messaging_event in entry.get('messaging', []):
                if messaging_event.get('message'):
                    sender_id = messaging_event['sender']['id']
                    message_text = messaging_event['message'].get('text', '')
                    
                    # Record lead
                    lead_manager.create_lead(sender_id, platform='instagram', source='direct')
                    lead_manager.record_interaction(sender_id, message_text)
                    
                    # Process message
                    response = chatbot.process_message(sender_id, message_text)
                    
                    # Send response
                    instagram.send_message(sender_id, response.get('text', ''))
        
        return 'OK', 200


@app.route('/webhook/whatsapp', methods=['GET', 'POST'])
def whatsapp_webhook():
    """WhatsApp webhook"""
    if request.method == 'GET':
        # Webhook verification
        mode = request.args.get('hub.mode')
        token = request.args.get('hub.verify_token')
        challenge = request.args.get('hub.challenge')
        
        if mode == 'subscribe' and token == os.getenv('FACEBOOK_VERIFY_TOKEN'):
            return challenge, 200
        return 'Verification failed', 403
    
    elif request.method == 'POST':
        data = request.get_json()
        
        # Process WhatsApp message
        parsed = whatsapp._parse_message(data)
        sender_id = parsed.get('user_id')
        message_text = parsed.get('text', '')
        message_type = parsed.get('message_type')
        
        # Handle different message types
        if message_type == 'audio':
            response_text = MediaHandler.handle_voice(parsed)
            whatsapp.send_message(sender_id, response_text)
        elif message_type == 'image':
            response_text = MediaHandler.handle_image(parsed)
            whatsapp.send_message(sender_id, response_text)
        elif message_type == 'text' and message_text:
            # Record lead
            lead_manager.create_lead(sender_id, platform='whatsapp', source='direct')
            lead_manager.record_interaction(sender_id, message_text)
            
            # Process message
            response = chatbot.process_message(sender_id, message_text)
            
            # Send response
            whatsapp.send_message(sender_id, response.get('text', ''))
        
        return 'OK', 200


@app.route('/products', methods=['GET'])
def get_products():
    """Get all products or search products"""
    query = request.args.get('q')
    category = request.args.get('category')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    
    if query:
        products = db.search_products(query)
    elif category:
        products = db.filter_by_category(category)
    elif min_price is not None and max_price is not None:
        products = db.filter_by_price_range(min_price, max_price)
    else:
        products = db.get_all_products()
    
    return jsonify({'products': products})


@app.route('/products/<product_id>', methods=['GET'])
def get_product(product_id):
    """Get product details"""
    product = db.get_product_by_id(product_id)
    
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    
    return jsonify({'product': product})


@app.route('/products/<product_id>/availability', methods=['GET'])
def check_availability(product_id):
    """Check product availability"""
    size = request.args.get('size')
    availability = db.check_availability(product_id, size)
    
    return jsonify(availability)


@app.route('/recommendations/<user_id>', methods=['GET'])
def get_recommendations(user_id):
    """Get personalized recommendations"""
    limit = request.args.get('limit', default=5, type=int)
    recommendations = recommendation_engine.get_recommendations(user_id, limit)
    
    return jsonify({'recommendations': recommendations})


@app.route('/orders', methods=['POST'])
def create_order():
    """
    Create new order
    
    Expected JSON:
    {
        "user_id": "user123",
        "items": [{"product_id": "TS001", "quantity": 2, "size": "L", "name": "...", "price": 350}],
        "customer_info": {"name": "...", "phone": "...", "address": "..."}
    }
    """
    data = request.get_json()
    
    user_id = data.get('user_id')
    items = data.get('items', [])
    customer_info = data.get('customer_info', {})
    
    if not user_id or not items:
        return jsonify({'error': 'user_id and items are required'}), 400
    
    order = order_tracker.create_order(user_id, items, customer_info)
    
    return jsonify({'order': order}), 201


@app.route('/orders/<order_id>', methods=['GET'])
def track_order(order_id):
    """Track order"""
    tracking_info = order_tracker.get_order_tracking_info(order_id)
    
    return jsonify({'tracking_info': tracking_info})


@app.route('/leads/<user_id>', methods=['GET', 'PUT'])
def manage_lead(user_id):
    """Get or update lead information"""
    if request.method == 'GET':
        lead = lead_manager.get_lead(user_id)
        
        if not lead:
            return jsonify({'error': 'Lead not found'}), 404
        
        return jsonify({'lead': lead})
    
    elif request.method == 'PUT':
        data = request.get_json()
        stage = data.get('stage')
        labels = data.get('labels', [])
        
        if stage:
            lead_manager.update_stage(user_id, stage)
        
        for label in labels:
            lead_manager.add_label(user_id, label)
        
        lead = lead_manager.get_lead(user_id)
        return jsonify({'lead': lead})


@app.route('/leads/stats', methods=['GET'])
def get_lead_stats():
    """Get lead statistics"""
    stats = lead_manager.get_statistics()
    return jsonify({'statistics': stats})


if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('DEBUG_MODE', 'True').lower() == 'true'
    
    print(f"Starting E-commerce Chatbot API on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
