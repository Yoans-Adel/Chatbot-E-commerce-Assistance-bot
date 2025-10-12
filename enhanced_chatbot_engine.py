"""
Enhanced Chatbot Engine with BWW API Integration
Uses Egyptian Arabic intent detection and live product API
"""
from typing import Dict, List, Optional
import logging
from bww_api_client import bww_client
from egyptian_intent_handler import intent_handler

logger = logging.getLogger(__name__)


class EnhancedChatbotEngine:
    """Enhanced chatbot engine with real API integration"""
    
    def __init__(self):
        """Initialize enhanced chatbot engine"""
        self.api_client = bww_client
        self.intent_handler = intent_handler
        self.context = {}  # Store conversation context per user
        
        # Response templates
        self.responses = {
            'greeting': [
                "أهلاً! 👋 أنا في خدمتك. عايز مساعدة في إيه؟",
                "السلام عليكم! 😊 إزاي أقدر أساعدك النهاردة؟",
                "مرحباً! أنا هنا علشان أساعدك تلاقي اللي محتاجه. عايز إيه؟"
            ],
            'farewell': [
                "شكراً ليك! لو احتجت حاجة تاني أنا هنا. 😊",
                "تسلم! يوم سعيد! 🌟",
                "باي باي! ارجع تاني لو احتجت حاجة. 👋"
            ],
            'no_products_found': "للأسف مفيش منتجات متاحة حالياً تطابق طلبك. جرب تبحث بطريقة تانية أو تواصل معانا للمساعدة. 🤔",
            'search_prompt': "تمام! عايز تدور على إيه بالظبط؟ مثلاً: تيشيرت قطن أبيض، بنطلون جينز، أو بيجاما أطفال. 🔍"
        }
    
    def process_message(self, user_id: str, message: str) -> Dict[str, any]:
        """
        Process user message and generate response
        
        Args:
            user_id: Unique user identifier
            message: User message in Egyptian Arabic
            
        Returns:
            Response dictionary with type and content
        """
        # Initialize context for new users
        if user_id not in self.context:
            self.context[user_id] = {
                'last_query': None,
                'last_products': [],
                'last_intent': None,
                'state': 'idle'
            }
        
        # Detect intent and extract entities
        intent_result = self.intent_handler.detect_intent(message)
        intent = intent_result['intent']
        entities = intent_result.get('entities', {})
        
        logger.info(f"User {user_id}: Intent={intent}, Entities={entities}")
        
        # Update context
        self.context[user_id]['last_query'] = message
        self.context[user_id]['last_intent'] = intent
        
        # Route by intent
        if intent == 'greeting':
            return self._handle_greeting()
        
        elif intent == 'farewell':
            return self._handle_farewell()
        
        elif intent == 'faq':
            faq_type = intent_result.get('faq_type')
            return self._handle_faq(faq_type)
        
        elif intent == 'product_search':
            return self._handle_product_search(user_id, message, entities)
        
        elif intent == 'price_inquiry':
            return self._handle_price_inquiry(user_id, message, entities)
        
        elif intent == 'availability_check':
            return self._handle_availability(user_id, message, entities)
        
        elif intent == 'order_status':
            return self._handle_order_status(user_id, message)
        
        elif intent == 'complaint':
            return self._handle_complaint(user_id, message)
        
        else:
            return self._handle_unknown(message)
    
    def _handle_greeting(self) -> Dict[str, any]:
        """Handle greeting intent"""
        import random
        return {
            'type': 'greeting',
            'text': random.choice(self.responses['greeting'])
        }
    
    def _handle_farewell(self) -> Dict[str, any]:
        """Handle farewell intent"""
        import random
        return {
            'type': 'farewell',
            'text': random.choice(self.responses['farewell'])
        }
    
    def _handle_faq(self, faq_type: str) -> Dict[str, any]:
        """Handle FAQ queries"""
        response = self.intent_handler.get_faq_response(faq_type)
        return {
            'type': 'faq',
            'faq_type': faq_type,
            'text': response
        }
    
    def _handle_product_search(self, user_id: str, message: str, entities: Dict) -> Dict[str, any]:
        """Handle product search queries"""
        
        # Build search query from entities
        search_term = None
        filters = {}
        
        # Extract product type for search
        if 'product_type' in entities:
            search_term = entities['product_type']
        
        # Extract category
        if 'category' in entities:
            if not search_term:
                search_term = entities['category']
        
        # Extract colors
        if 'colors_en' in entities:
            filters['colors'] = entities['colors_en']
        
        # Extract material
        if 'material_en' in entities:
            filters['material'] = entities['material_en']
        
        # If no specific search term, use the whole message
        if not search_term:
            # Try to extract keywords from message
            search_term = self._extract_search_keywords(message)
        
        # Search products with API/Local hybrid approach
        try:
            if search_term or filters:
                products = []
                api_failed = False
                
                # Try BWW API first
                try:
                    logger.info(f"Attempting BWW API search for: {search_term}")
                    products = self.api_client.search_products(
                        query=search_term or "",
                        limit=5
                    )
                    logger.info(f"✅ BWW API returned {len(products)} products")
                except Exception as api_error:
                    logger.warning(f"⚠️ BWW API failed: {api_error}. Falling back to local database.")
                    api_failed = True
                
                # Fallback to local database if API fails
                if api_failed or not products:
                    try:
                        from database_handler import ProductDatabase
                        db = ProductDatabase()
                        
                        # Search local products
                        local_products = db.search_products(search_term or "")[:5]
                        
                        # Convert to API format for consistent handling
                        products = [
                            {
                                'id': p.get('id'),
                                'name': p.get('name'),
                                'final_price': p.get('price'),
                                'stock_quantity': p.get('stock', 0),
                                'category': p.get('category', ''),
                                'image_url': None,
                                'rating': p.get('rating', 0),
                                'reviews_count': 0
                            }
                            for p in local_products
                        ]
                        
                        if products:
                            logger.info(f"✅ Local database returned {len(products)} products")
                        else:
                            logger.warning("⚠️ No products found in local database either")
                    
                    except Exception as db_error:
                        logger.error(f"❌ Local database also failed: {db_error}")
                        products = []
                
                # Store in context
                self.context[user_id]['last_products'] = products
                
                if products:
                    return self._format_product_list(products, entities)
                else:
                    return {
                        'type': 'no_results',
                        'text': self.responses['no_products_found']
                    }
            else:
                return {
                    'type': 'search_prompt',
                    'text': self.responses['search_prompt']
                }
        
        except Exception as e:
            logger.error(f"Product search error: {e}")
            return {
                'type': 'error',
                'text': "عذراً، في مشكلة في البحث حالياً. جرب تاني بعد شوية. 😔"
            }
    
    def _handle_price_inquiry(self, user_id: str, message: str, entities: Dict) -> Dict[str, any]:
        """Handle price inquiry"""
        # Use product search logic
        return self._handle_product_search(user_id, message, entities)
    
    def _handle_availability(self, user_id: str, message: str, entities: Dict) -> Dict[str, any]:
        """Handle availability check"""
        result = self._handle_product_search(user_id, message, entities)
        
        # Add availability info to response
        if result['type'] == 'product_list' and 'products' in result:
            text = result['text']
            text += "\n\n💡 **ملحوظة:** المنتجات المتاحة معروضة أعلاه مع الكمية المتوفرة."
            result['text'] = text
        
        return result
    
    def _handle_order_status(self, user_id: str, message: str) -> Dict[str, any]:
        """Handle order status inquiry"""
        return {
            'type': 'order_status',
            'text': """
📦 **تتبع الطلب:**
علشان أقدر أساعدك في تتبع طلبك، محتاج:
- رقم الطلب (Order Number)
- رقم الشحنة (Tracking Number)

ممكن تبعتلي واحد منهم وأنا هساعدك تتبع الطلب. 📱

أو تقدر تدخل على حسابك في الموقع وتتابع الطلب من هناك:
🔗 https://bww-store.com/my-orders
            """
        }
    
    def _handle_complaint(self, user_id: str, message: str) -> Dict[str, any]:
        """Handle complaint or issue"""
        return {
            'type': 'complaint',
            'text': """
😔 **متأسفين للمشكلة!**

نحن نأخذ شكواك على محمل الجد. علشان نقدر نساعدك بشكل أفضل:

1. **تواصل مع خدمة العملاء:**
   📞 تليفون: 01XXXXXXXXX
   📱 واتساب: 01XXXXXXXXX
   📧 إيميل: support@bww-store.com

2. **جهز المعلومات دي:**
   - رقم الطلب
   - صورة للمنتج أو المشكلة
   - وصف المشكلة بالتفصيل

3. **أوقات العمل:**
   السبت - الخميس: 9 صباحاً - 6 مساءً
   (نرد عليك في خلال 24 ساعة)

هنكون معاك لحد ما نحل المشكلة! 💪
            """
        }
    
    def _handle_unknown(self, message: str) -> Dict[str, any]:
        """Handle unknown intent"""
        return {
            'type': 'unknown',
            'text': """
عذراً، مش فاهم قصدك إيه بالظبط. 🤔

ممكن تساعدني أكتر وتقولي:
- **عايز تدور على منتج معين؟** (مثلاً: تيشيرت قطن أبيض)
- **عندك سؤال عن الأسعار أو التوصيل؟**
- **محتاج تتبع طلبك؟**
- **عندك مشكلة أو استفسار؟**

أنا هنا علشان أساعدك! 😊
            """
        }
    
    def _format_product_list(self, products: List[Dict], entities: Dict) -> Dict[str, any]:
        """Format product list for display"""
        
        if not products:
            return {
                'type': 'no_results',
                'text': self.responses['no_products_found']
            }
        
        # Build response text
        response_parts = []
        
        # Add header with search info
        header = "🎯 **لقيت المنتجات دي ليك:**\n"
        if entities.get('product_type'):
            header += f"نوع: {entities.get('product_type')}\n"
        if entities.get('colors'):
            header += f"اللون: {', '.join(entities['colors'])}\n"
        if entities.get('material'):
            header += f"الخامة: {entities['material']}\n"
        
        response_parts.append(header)
        response_parts.append("---\n")
        
        # Add products
        for i, product in enumerate(products[:5], 1):
            product_text = self.api_client.format_product_for_chat(product, language="ar")
            response_parts.append(f"**{i}. {product_text}**\n")
        
        # Add footer
        if len(products) > 5:
            response_parts.append(f"\n💡 في {len(products) - 5} منتج تاني. عايز تشوفهم؟")
        
        return {
            'type': 'product_list',
            'text': "\n".join(response_parts),
            'products': products
        }
    
    def _extract_search_keywords(self, message: str) -> Optional[str]:
        """Extract search keywords from message"""
        # Remove common question words
        stop_words = ['عايز', 'عاوز', 'محتاج', 'عندك', 'فيه', 'في', 'ايه', 'إيه', 
                      'بكام', 'بكم', 'موجود', 'متوفر']
        
        words = message.split()
        keywords = [w for w in words if w not in stop_words and len(w) > 2]
        
        return ' '.join(keywords[:3]) if keywords else None


# Create global instance
enhanced_chatbot = EnhancedChatbotEngine()
