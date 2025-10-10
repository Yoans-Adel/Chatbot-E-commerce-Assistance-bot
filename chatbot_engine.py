"""
Core Chatbot Engine
Handles natural language processing and response generation
"""
from typing import Dict, List, Optional, Tuple
import re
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
        Process incoming message and generate response
        
        Args:
            user_id: Unique user identifier
            message: User's message
            
        Returns:
            Response dictionary with text and optional data
        """
        message = message.strip()
        
        # Initialize context for new users
        if user_id not in self.context:
            self.context[user_id] = {
                'last_query': None,
                'last_products': [],
                'state': 'idle'
            }
        
        # Check FAQ first
        faq_result = self.faq.match_faq(message)
        if faq_result:
            category, answer = faq_result
            
            # Special handling for price inquiries
            if category == 'price_inquiry' and self._contains_product_mention(message):
                products = self._extract_product_info(message)
                if products:
                    return self._format_product_response(products, user_id)
            
            return {
                'type': 'faq',
                'category': category,
                'text': answer
            }
        
        # Check for product queries
        if self._is_product_query(message):
            return self._handle_product_query(user_id, message)
        
        # Check for comparison requests
        if self._is_comparison_query(message):
            return self._handle_comparison(user_id, message)
        
        # Check for availability queries
        if self._is_availability_query(message):
            return self._handle_availability(user_id, message)
        
        # Default response
        return {
            'type': 'general',
            'text': 'عذراً، مش فاهم قصدك إيه بالظبط 🤔\nممكن توضحلي أكتر؟ أو تقولي:\n- اسم المنتج اللي عايزه\n- "عايز أشوف المنتجات"\n- "بكام؟"'
        }
    
    def _is_product_query(self, message: str) -> bool:
        """Check if message is asking about products"""
        product_keywords = [
            'منتج', 'تيشيرت', 'بنطلون', 'قميص', 'جينز', 'عايز', 'محتاج',
            'اشوف', 'products', 'show', 'قطن', 'كاروهات'
        ]
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in product_keywords)
    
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
    
    def _handle_comparison(self, user_id: str, message: str) -> Dict:
        """Handle product comparison requests"""
        # Get products to compare
        products = self._extract_product_info(message)
        
        if not products:
            # Use last viewed products if available
            products = self.context[user_id].get('last_products', [])
        
        if len(products) < 2:
            return {
                'type': 'comparison',
                'text': 'علشان أقارنلك، محتاج على الأقل منتجين.\nقولي أسماء المنتجات اللي عايز تقارن بينهم؟'
            }
        
        # Sort by price for comparison
        sorted_products = sorted(products, key=lambda x: x.get('price', 0))
        
        text = "مقارنة المنتجات (من الأرخص للأغلى):\n\n"
        
        for i, product in enumerate(sorted_products, 1):
            text += f"{i}. {product.get('name')}\n"
            text += f"   💰 السعر: {product.get('price')} جنيه\n"
            text += f"   📏 المقاسات: {', '.join(product.get('sizes_available', []))}\n"
            
            # Check availability
            stock = product.get('stock_quantity', {})
            total = sum(stock.values()) if isinstance(stock, dict) else 0
            text += f"   {'✅ متوفر' if total > 0 else '❌ غير متوفر'}\n\n"
        
        # Add price difference if 2 products
        if len(sorted_products) == 2:
            price_diff = sorted_products[1]['price'] - sorted_products[0]['price']
            text += f"📊 الفرق في السعر: {price_diff} جنيه\n"
        
        return {
            'type': 'comparison',
            'text': text,
            'products': sorted_products
        }
    
    def _handle_availability(self, user_id: str, message: str) -> Dict:
        """Handle availability queries"""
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
