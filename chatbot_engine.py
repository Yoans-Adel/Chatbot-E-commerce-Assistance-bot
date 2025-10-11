"""
Core Chatbot Engine
Handles natural language processing and response generation
"""
from typing import Dict, List, Optional, Tuple
import re
import difflib
from database_handler import ProductDatabase
from faq_system import FAQSystem


class ChatbotEngine:
    """Main chatbot engine for handling customer queries"""
    
    def __init__(self, db_path: str = "products.json"):
        """
        Initialize chatbot engine
        
        Args:
            db_path: Path to products database
        """
        self.db = ProductDatabase(db_path)
        self.faq = FAQSystem()
        self.context = {}  # Store conversation context per user
    
    def process_message(self, user_id: str, message: str) -> Dict[str, any]:
        """
        Process incoming message and generate response using EgyptianNLPProcessor for intent extraction and fuzzy matching.
        """
        import difflib
        from config import NLP_ENGINE
        message = message.strip()
        if NLP_ENGINE == "arabic_llm":
            from arabic_llm import ArabicLLM
            llm = ArabicLLM()
            intent, _ = llm.classify_intent(message)
            products = []  # Optionally use llm.semantic_search for product extraction
            size = color = price_range = None
            analysis = {'intent': intent, 'products': products, 'size': size, 'color': color, 'price_range': price_range}
        else:
            from egyptian_nlp import get_nlp_processor
            nlp = get_nlp_processor()
            analysis = nlp.analyze_message(message)
            intent = analysis.get('intent')
            products = analysis.get('products')
            size = analysis.get('size')
            color = analysis.get('color')
            price_range = analysis.get('price_range')
        
        # Initialize context for new users
        if user_id not in self.context:
            self.context[user_id] = {
                'last_query': None,
                'last_products': [],
                'state': 'idle'
            }
        
        # FAQ fallback if intent is None
        faq_result = self.faq.match_faq(message)
        if faq_result and not intent:
            category, answer = faq_result
            if category == 'price_inquiry' and products:
                found_products = self._fuzzy_find_products(products)
                if found_products:
                    return self._format_product_response(found_products, user_id)
            return {
                'type': 'faq',
                'category': category,
                'text': answer
            }
        
        # Route by intent (expanded)
        if intent == 'product_search':
            found_products = self._fuzzy_find_products(products)
            return self._format_product_response(found_products, user_id)
        elif intent == 'price_inquiry':
            found_products = self._fuzzy_find_products(products)
            if found_products:
                return self._format_product_response(found_products, user_id)
            return {
                'type': 'faq',
                'category': 'price_inquiry',
                'text': self.faq.faqs['price_inquiry']['answer']
            }
        elif intent == 'availability':
            found_products = self._fuzzy_find_products(products)
            return self._handle_availability(user_id, message, found_products)
        elif intent == 'comparison':
            found_products = self._fuzzy_find_products(products)
            return self._handle_comparison(user_id, message, found_products)
        elif intent == 'order_tracking':
            return {
                'type': 'order_tracking',
                'text': self.faq.faqs['order_tracking']['answer']
            }
        elif intent == 'returns':
            return {
                'type': 'returns',
                'text': self.faq.faqs['returns']['answer']
            }
        elif intent == 'payment_methods':
            return {
                'type': 'payment_methods',
                'text': self.faq.faqs['payment_methods']['answer']
            }
        elif intent == 'shipping':
            return {
                'type': 'shipping',
                'text': self.faq.faqs['shipping']['answer']
            }
        elif intent == 'offers':
            return {
                'type': 'offers',
                'text': self.faq.faqs['offers']['answer']
            }
        elif intent == 'contact':
            return {
                'type': 'contact',
                'text': self.faq.faqs['contact']['answer']
            }
        elif intent == 'greeting':
            return {
                'type': 'greeting',
                'text': self.faq.faqs['greeting']['answer']
            }
        elif intent == 'help':
            return {
                'type': 'help',
                'text': self.faq.faqs['help']['answer']
            }
        elif intent == 'thanks':
            return {
                'type': 'thanks',
                'text': self.faq.faqs['thanks']['answer']
            }
        elif intent == 'order_confirmation':
            customer_type = self.context[user_id].get('customer_type', 'retail')
            return self.handle_order_request(customer_type)
        # Fallback for unknown/other intents
        return {
            'type': 'general',
            'text': 'عذراً، مش فاهم قصدك إيه بالظبط 🤔\nممكن توضحلي أكتر؟ أو تقولي:\n- اسم المنتج اللي عايزه\n- "عايز أشوف المنتجات"\n- "بكام؟"'
        }
    
    def _fuzzy_find_products(self, product_names):
        """Fuzzy match product names to database products"""
        if not product_names:
            return []
        products = self.db.get_all_products()
        all_names = [p.get('name', '') for p in products]
        found = []
        for name in product_names:
            matches = difflib.get_close_matches(name, all_names, n=3, cutoff=0.6)
            for match in matches:
                for p in products:
                    if p.get('name', '') == match and p not in found:
                        found.append(p)
        return found
    
    def _is_comparison_query(self, message: str) -> bool:
        """Check if message is asking for product comparison"""
        comparison_keywords = [
            'قارن', 'compare', 'comparison', 'مقارنة', 'الفرق', 'اختلاف',
            'أرخص', 'أغلى', 'الأفضل'
        ]
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in comparison_keywords)
    
    def _is_availability_query(self, message: str) -> bool:
        """Check if message is asking about availability"""
        availability_keywords = [
            'متوفر', 'موجود', 'available', 'عندك', 'في المخزون'
        ]
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in availability_keywords)
    
    def _contains_product_mention(self, message: str) -> bool:
        """Check if message mentions a specific product"""
        products = self.db.get_all_products()
        message_lower = message.lower()
        
        for product in products:
            product_name = product.get('name', '').lower()
            # Check if product name or key words from it appear in message
            words = product_name.split()
            if any(word in message_lower for word in words if len(word) > 3):
                return True
        
        return False
    
    def _extract_product_info(self, message: str) -> List[Dict]:
        """Extract product information from message"""
        message_lower = message.lower()
        found_products = []
        
        # Try to find products by searching
        products = self.db.get_all_products()
        for product in products:
            product_name = product.get('name', '').lower()
            words = product_name.split()
            
            # Check if significant words from product name appear in message
            matches = sum(1 for word in words if len(word) > 3 and word in message_lower)
            if matches > 0:
                found_products.append(product)
        
        # If no specific product found, try searching
        if not found_products:
            # Extract potential search terms
            search_terms = [word for word in message_lower.split() 
                          if len(word) > 3 and word not in ['بكام', 'كام', 'سعر']]
            
            for term in search_terms:
                results = self.db.search_products(term)
                found_products.extend(results)
        
        # Remove duplicates
        seen = set()
        unique_products = []
        for p in found_products:
            pid = p.get('product_id')
            if pid not in seen:
                seen.add(pid)
                unique_products.append(p)
        
        return unique_products
    
    def _handle_product_query(self, user_id: str, message: str) -> Dict:
        """Handle product search queries"""
        # Try to extract product info
        products = self._extract_product_info(message)
        
        if not products:
            # Show all products if no specific match
            products = self.db.get_all_products()
            text = "عندنا المنتجات دي المتاحة:\n\n"
        else:
            text = "لقيت المنتجات دي:\n\n"
        
        # Store products in context
        self.context[user_id]['last_products'] = products
        
        return self._format_product_response(products, user_id, text)
    
    def _handle_comparison(self, user_id: str, message: str, products=None) -> Dict:
        """Handle product comparison requests with fuzzy matching"""
        if products is None:
            products = self._extract_product_info(message)
        if not products:
            products = self.context[user_id].get('last_products', [])
        if len(products) < 2:
            return {
                'type': 'comparison',
                'text': 'علشان أقارنلك، محتاج على الأقل منتجين.\nقولي أسماء المنتجات اللي عايز تقارن بينهم؟'
            }
        sorted_products = sorted(products, key=lambda x: x.get('price', 0))
        text = "مقارنة المنتجات (من الأرخص للأغلى):\n\n"
        for i, product in enumerate(sorted_products, 1):
            text += f"{i}. {product.get('name')}\n"
            text += f"   💰 السعر: {product.get('price')} جنيه\n"
            text += f"   📏 المقاسات: {', '.join(product.get('sizes_available', []))}\n"
            stock = product.get('stock_quantity', {})
            total = sum(stock.values()) if isinstance(stock, dict) else 0
            text += f"   {'✅ متوفر' if total > 0 else '❌ غير متوفر'}\n\n"
        if len(sorted_products) == 2:
            price_diff = sorted_products[1]['price'] - sorted_products[0]['price']
            text += f"📊 الفرق في السعر: {price_diff} جنيه\n"
        return {
            'type': 'comparison',
            'text': text,
            'products': sorted_products
        }
    
    def _handle_availability(self, user_id: str, message: str, products=None) -> Dict:
        """Handle availability queries with fuzzy matching"""
        if products is None:
            products = self._extract_product_info(message)
        if not products:
            return {
                'type': 'availability',
                'text': 'قولي اسم المنتج اللي عايز تعرف متوفر ولا لأ؟'
            }
        text = ""
        for product in products:
            product_id = product.get('product_id')
            availability = self.db.check_availability(product_id)
            text += f"📦 {product.get('name')}\n"
            text += f"{availability['message']}\n"
            if availability.get('available_sizes'):
                text += f"المقاسات المتاحة: {', '.join(availability['available_sizes'])}\n"
            text += "\n"
        return {
            'type': 'availability',
            'text': text,
            'products': products
        }
    
    def _format_product_response(self, products: List[Dict], user_id: str, 
                                 prefix: str = "") -> Dict:
        """Format products into a response"""
        text = prefix
        
        for product in products[:5]:  # Limit to 5 products
            text += self.db.get_product_details(product.get('product_id'))
            text += "\n---\n\n"
        
        if len(products) > 5:
            text += f"وفيه {len(products) - 5} منتج تاني. عايز تشوفهم؟"
        
        return {
            'type': 'products',
            'text': text,
            'products': products[:5]
        }
    
    def clear_context(self, user_id: str):
        """Clear conversation context for a user"""
        if user_id in self.context:
            del self.context[user_id]
    
    ORDER_CONFIRMATION_MSG = (
        "علشان نأكد الأوردر ونجهزه للشحن 🚚، محتاجين من حضرتك تبعتلنا البيانات دي:\n"
        "الاسم  ✍\n"
        "العنوان بالتفصيل 🏠\n"
        "المحافظة 📍\n"
        "رقم التليفون 📞\n\n"
        "بعد استلام البيانات هنأكدلك الأوردر ونشحنه على طول ✅.\n\n"
        "✅ مميزات الشراء أونلاين من خلالنا:\n"
        "دفع عند الاستلام 💵\n"
        "متاح المعاينة قبل الاستلام 👀\n"
        "الشحن موحد ٧٠ جنية للقطاعي."
    )

    WHOLESALE_REDIRECT_MSG = (
        "عميل الجمله بيتحول وبيكون ليه سيستم مختلف. يرجى التواصل معنا على الواتس: 01029852985"
    )

    def handle_order_request(self, customer_type):
        if customer_type == "قطاعي":
            return self.ORDER_CONFIRMATION_MSG
        elif customer_type == "جمله":
            return self.WHOLESALE_REDIRECT_MSG
        else:
            return "يرجى تحديد نوع العميل (قطاعي أو جمله) للمتابعة."
