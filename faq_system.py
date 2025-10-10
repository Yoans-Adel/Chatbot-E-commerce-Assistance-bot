"""
FAQ System for E-commerce Chatbot
Handles frequently asked questions in Egyptian dialect
"""
from typing import Dict, List, Optional, Tuple
import re


class FAQSystem:
    """Handles FAQ queries with Egyptian dialect support"""
    
    def __init__(self):
        """Initialize FAQ system with common questions and answers"""
        self.faqs = self._load_faqs()
        self.patterns = self._compile_patterns()
    
    def _load_faqs(self) -> Dict[str, Dict[str, any]]:
        """Load FAQ data"""
        return {
            'price_inquiry': {
                'patterns': [
                    'بكام', 'بكم', 'سعر', 'كام', 'تمن', 'ثمن', 'price',
                    'السعر', 'الاسعار', 'اسعار'
                ],
                'answer': 'عندنا منتجات بأسعار مختلفة. ممكن تقولي اسم المنتج اللي عايزه وهقولك السعر بالظبط؟ 💰'
            },
            'sizes': {
                'patterns': [
                    'مقاس', 'مقاسات', 'sizes', 'size', 'ايه المقاسات',
                    'المقاس', 'القياس', 'قياسات'
                ],
                'answer': 'عندنا مقاسات مختلفة حسب المنتج. ممكن تقولي اسم المنتج وهقولك المقاسات المتوفرة؟ 📏'
            },
            'availability': {
                'patterns': [
                    'متوفر', 'موجود', 'available', 'في المخزون', 'عندك',
                    'متاح', 'موجود', 'فيه'
                ],
                'answer': 'اكيد! قولي اسم المنتج والمقاس وهشوفلك المخزون ✅'
            },
            'shipping': {
                'patterns': [
                    'شحن', 'توصيل', 'delivery', 'shipping', 'مصاريف الشحن',
                    'التوصيل', 'الشحن', 'هيوصل امتى', 'موعد التوصيل'
                ],
                'answer': 'التوصيل خلال 3-5 أيام عمل 🚚\nالشحن مجاني للطلبات فوق 500 جنيه\nوإلا مصاريف الشحن 50 جنيه'
            },
            'payment_methods': {
                'patterns': [
                    'دفع', 'payment', 'الدفع', 'هدفع ازاي', 'طرق الدفع',
                    'كاش', 'cash', 'فيزا', 'visa', 'كريديت'
                ],
                'answer': 'طرق الدفع المتاحة: 💳\n- كاش عند الاستلام\n- فيزا/ماستركارد\n- فودافون كاش\n- محافظ إلكترونية'
            },
            'returns': {
                'patterns': [
                    'استرجاع', 'مرتجع', 'return', 'exchange', 'استبدال',
                    'رجع', 'ارجع', 'استلام', 'ارجاع'
                ],
                'answer': 'سياسة الاسترجاع: 🔄\n- إمكانية الاسترجاع خلال 14 يوم\n- المنتج لازم يكون بحالته الأصلية\n- مع الإيصال الأصلي'
            },
            'contact': {
                'patterns': [
                    'اتصل', 'contact', 'رقم', 'number', 'phone', 'تواصل',
                    'كلم', 'موبايل', 'تليفون', 'هاتف'
                ],
                'answer': 'للتواصل معانا: 📞\n- واتساب: 01234567890\n- فيسبوك: متاح 24/7\n- البريد: support@store.com'
            },
            'greeting': {
                'patterns': [
                    'السلام عليكم', 'صباح الخير', 'مساء الخير', 'هاي', 'hi',
                    'hello', 'مرحبا', 'اهلا', 'ازيك', 'عامل ايه'
                ],
                'answer': 'أهلاً وسهلاً! 👋\nإزيك؟ أنا هنا علشان أساعدك في أي حاجة تحتاجها من المنتجات عندنا.\nعايز تعرف حاجة معينة؟'
            },
            'thanks': {
                'patterns': [
                    'شكرا', 'thanks', 'thank you', 'متشكر', 'تسلم',
                    'ثانكس', 'شكراً'
                ],
                'answer': 'العفو! 🙏 أنا تحت أمرك في أي وقت. محتاج حاجة تانية؟'
            },
            'order_tracking': {
                'patterns': [
                    'تتبع', 'track', 'order', 'طلبي', 'الاورد', 'الطلب',
                    'فين الطلب', 'وصل فين'
                ],
                'answer': 'علشان أتتبعلك الطلب، ابعتلي رقم الطلب (Order ID) وهشوفلك وصل فين 📦'
            },
            'offers': {
                'patterns': [
                    'عرض', 'offers', 'discount', 'خصم', 'تخفيض',
                    'عروض', 'تخفيضات', 'اوفر'
                ],
                'answer': 'عروضنا الحالية: 🎁\n- خصم 20% على الطلبات فوق 1000 جنيه\n- اشتري 2 واحصل على خصم 15%\n- تابع صفحتنا لأحدث العروض!'
            }
        }
    
    def _compile_patterns(self) -> Dict[str, List[re.Pattern]]:
        """Compile regex patterns for efficient matching"""
        compiled = {}
        for category, data in self.faqs.items():
            compiled[category] = [
                re.compile(r'\b' + re.escape(pattern) + r'\b', re.IGNORECASE)
                for pattern in data['patterns']
            ]
        return compiled
    
    def match_faq(self, query: str) -> Optional[Tuple[str, str]]:
        """
        Match user query to FAQ
        
        Args:
            query: User's question
            
        Returns:
            Tuple of (category, answer) or None if no match
        """
        query = query.strip()
        
        # Check each FAQ category
        for category, patterns in self.patterns.items():
            for pattern in patterns:
                if pattern.search(query):
                    return (category, self.faqs[category]['answer'])
        
        return None
    
    def get_all_faqs(self) -> List[Dict[str, str]]:
        """
        Get all FAQs in a formatted way
        
        Returns:
            List of FAQ dictionaries
        """
        result = []
        for category, data in self.faqs.items():
            result.append({
                'category': category,
                'question': data['patterns'][0],
                'answer': data['answer']
            })
        return result
    
    def add_custom_faq(self, category: str, patterns: List[str], answer: str):
        """
        Add a custom FAQ
        
        Args:
            category: FAQ category identifier
            patterns: List of trigger patterns
            answer: FAQ answer
        """
        self.faqs[category] = {
            'patterns': patterns,
            'answer': answer
        }
        # Recompile patterns
        self.patterns[category] = [
            re.compile(r'\b' + re.escape(pattern) + r'\b', re.IGNORECASE)
            for pattern in patterns
        ]
