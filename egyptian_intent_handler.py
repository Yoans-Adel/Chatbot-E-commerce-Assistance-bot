"""
Enhanced Egyptian Arabic Intent Recognition
Uses pattern matching and keyword detection for Egyptian dialect
"""
import re
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class EgyptianIntentHandler:
    """Handle Egyptian Arabic intent recognition and entity extraction"""
    
    def __init__(self):
        """Initialize intent patterns and entities"""
        
        # Product search intents
        self.search_patterns = [
            r'عايز|عاوز|محتاج|دور على|ابحث عن|بدور على',
            r'عندك|عندكم|موجود|متوفر',
            r'فيه|في|ايه|إيه',
            r'ورين?ي|اعرضل?ي|شوفن?ي'
        ]
        
        # Price inquiry intents
        self.price_patterns = [
            r'بكام|بكم|ثمن|سعر|تمن|بيكام',
            r'كام|كم',
            r'غالي|رخيص|تقريب'
        ]
        
        # Availability check intents
        self.availability_patterns = [
            r'موجود|متوفر|متاح|في المخزن|فاضل',
            r'خلص|نفذ|مفيش',
            r'هيجي امتى|هييجي|هيوصل'
        ]
        
        # Order status intents
        self.order_patterns = [
            r'طلب|أوردر|اوردر',
            r'فين|وين|وصل|جه|جاء',
            r'استلم|استلام|توصيل'
        ]
        
        # Complaint/issue intents
        self.complaint_patterns = [
            r'مشكلة|عطلان|باظ|مش شغال',
            r'غلط|خطأ|مش زي ما طلبت',
            r'عايز ارجع|استرجاع|استبدال'
        ]
        
        # Greeting intents
        self.greeting_patterns = [
            r'^(السلام عليكم|سلام|أهلا|اهلا|صباح الخير|مساء الخير|هاي|هالو)',
            r'^(ازيك|ازيكم|عامل ايه|عاملين ايه)',
        ]
        
        # Farewell intents
        self.farewell_patterns = [
            r'(شكرا|تسلم|ميرسي|مرسي|ثانكس)',
            r'(باي|وداعا|سلام|مع السلامة)',
            r'(خلاص|كفاية|كده تمام)'
        ]
        
        # Product categories in Egyptian Arabic
        self.categories = {
            'رجالي': ["Men's Fashion", 'رجال', 'رجالي', 'للرجال'],
            'حريمي': ["Women's Fashion", 'ستات', 'حريمي', 'للستات', 'نسائي'],
            'أطفال': ["Kids' Fashion", 'أطفال', 'عيال', 'أولاد', 'بنات', 'أطفال'],
        }
        
        # Product types in Egyptian Arabic
        self.product_types = {
            'تيشيرت': ['تيشيرت', 'تي شيرت', 'بلوزة', 'تشيرت'],
            'بنطلون': ['بنطلون', 'بنطال', 'جينز', 'جينز', 'شورت'],
            'فستان': ['فستان', 'جلابية', 'جلباب'],
            'جاكيت': ['جاكيت', 'جاكت', 'كوت', 'معطف', 'سويت شيرت'],
            'حذاء': ['حذاء', 'شوز', 'شوزة', 'جزمة', 'صندل'],
            'بيجاما': ['بيجاما', 'لبس نوم', 'بيجامة'],
        }
        
        # Colors in Egyptian Arabic
        self.colors = {
            'أبيض': ['white', 'أبيض', 'ابيض', 'وايت'],
            'أسود': ['black', 'أسود', 'اسود', 'بلاك'],
            'أحمر': ['red', 'أحمر', 'احمر', 'ريد'],
            'أزرق': ['blue', 'أزرق', 'ازرق', 'بلو', 'كحلي'],
            'أخضر': ['green', 'أخضر', 'اخضر', 'جرين'],
            'أصفر': ['yellow', 'أصفر', 'اصفر', 'يلو'],
            'رمادي': ['gray', 'رمادي', 'جراي', 'سلفر'],
            'بني': ['brown', 'بني', 'براون', 'بيج'],
            'بينك': ['pink', 'بينك', 'وردي', 'بمبي'],
        }
        
        # Materials in Egyptian Arabic
        self.materials = {
            'قطن': ['cotton', 'قطن', 'كوتون', 'قطني'],
            'بوليستر': ['polyester', 'بوليستر', 'بوليستير'],
            'حرير': ['silk', 'حرير', 'سيلك'],
            'جينز': ['denim', 'جينز', 'دينم'],
            'صوف': ['wool', 'صوف', 'ول'],
            'كتان': ['linen', 'كتان', 'لينن'],
        }
        
        # Sizes in Egyptian Arabic
        self.sizes = {
            'صغير': ['small', 'S', 'صغير', 'سمول'],
            'متوسط': ['medium', 'M', 'متوسط', 'ميديوم'],
            'كبير': ['large', 'L', 'كبير', 'لارج'],
            'اكس لارج': ['XL', 'extra large', 'اكس لارج', 'كبير جدا'],
            'XXL': ['XXL', 'دبل اكس', 'كبير اوي'],
        }
        
        # FAQ responses
        self.faqs = {
            'shipping': {
                'patterns': [r'توصيل|شحن|الديليفري|هيوصل|هيجي'],
                'response': """
🚚 **التوصيل والشحن:**
- التوصيل في القاهرة والجيزة: 1-2 يوم عمل
- التوصيل للمحافظات: 2-4 أيام عمل
- رسوم التوصيل: 30 جنيه (مجاني للطلبات فوق 500 جنيه)
- يمكنك تتبع طلبك من خلال رقم الشحنة
                """
            },
            'return': {
                'patterns': [r'استرجاع|ارجاع|استبدال|ترجيع'],
                'response': """
🔄 **سياسة الاسترجاع والاستبدال:**
- يمكنك استرجاع المنتج خلال 14 يوم من الاستلام
- المنتج لازم يكون في حالته الأصلية مع الباركود
- الاستبدال مجاني للمقاسات والألوان
- الاسترجاع يتم في خلال 7-10 أيام عمل
                """
            },
            'payment': {
                'patterns': [r'دفع|الدفع|الفلوس|بطاقة|كاش|كارت'],
                'response': """
💳 **طرق الدفع المتاحة:**
- الدفع عند الاستلام (كاش)
- فيزا وماستركارد
- فوري وفودافون كاش
- الدفع آمن 100% ومشفر
                """
            },
            'sizes': {
                'patterns': [r'مقاس|مقاسات|سايز'],
                'response': """
📏 **دليل المقاسات:**
- Small (S): صدر 90-95 سم
- Medium (M): صدر 95-100 سم
- Large (L): صدر 100-105 سم
- Extra Large (XL): صدر 105-115 سم
- تقدر تشوف جدول المقاسات التفصيلي على صفحة المنتج
                """
            },
            'warranty': {
                'patterns': [r'ضمان|جارنتي|كفالة'],
                'response': """
✅ **الضمان:**
- جميع المنتجات مضمونة ضد عيوب الصناعة
- يمكنك استبدال المنتج المعيب خلال 30 يوم
- الضمان لا يشمل سوء الاستخدام
                """
            },
            'contact': {
                'patterns': [r'تواصل|اتصل|تليفون|رقم|واتساب|ايميل'],
                'response': """
📞 **تواصل معنا:**
- واتساب: 01XXXXXXXXX
- تليفون: 01XXXXXXXXX
- البريد الإلكتروني: support@bww-store.com
- نرد عليك في خلال 24 ساعة
                """
            }
        }
    
    def detect_intent(self, message: str) -> Dict[str, any]:
        """
        Detect user intent from Egyptian Arabic message
        
        Args:
            message: User message in Egyptian Arabic
            
        Returns:
            Dictionary containing intent and extracted entities
        """
        message_lower = message.lower().strip()
        
        result = {
            'intent': 'unknown',
            'entities': {},
            'confidence': 0.0
        }
        
        # Check greetings
        if self._match_patterns(message_lower, self.greeting_patterns):
            result['intent'] = 'greeting'
            result['confidence'] = 0.95
            return result
        
        # Check farewells
        if self._match_patterns(message_lower, self.farewell_patterns):
            result['intent'] = 'farewell'
            result['confidence'] = 0.95
            return result
        
        # Check FAQs
        faq_result = self._check_faqs(message_lower)
        if faq_result:
            result['intent'] = 'faq'
            result['faq_type'] = faq_result
            result['confidence'] = 0.9
            return result
        
        # Extract entities
        entities = self._extract_entities(message_lower)
        result['entities'] = entities
        
        # Check product search
        if self._match_patterns(message_lower, self.search_patterns) or entities.get('product_type'):
            result['intent'] = 'product_search'
            result['confidence'] = 0.8
            return result
        
        # Check price inquiry
        if self._match_patterns(message_lower, self.price_patterns):
            result['intent'] = 'price_inquiry'
            result['confidence'] = 0.85
            return result
        
        # Check availability
        if self._match_patterns(message_lower, self.availability_patterns):
            result['intent'] = 'availability_check'
            result['confidence'] = 0.85
            return result
        
        # Check order status
        if self._match_patterns(message_lower, self.order_patterns):
            result['intent'] = 'order_status'
            result['confidence'] = 0.85
            return result
        
        # Check complaints
        if self._match_patterns(message_lower, self.complaint_patterns):
            result['intent'] = 'complaint'
            result['confidence'] = 0.8
            return result
        
        # If entities found but no specific intent, assume product search
        if entities:
            result['intent'] = 'product_search'
            result['confidence'] = 0.7
        
        return result
    
    def _match_patterns(self, text: str, patterns: List[str]) -> bool:
        """Check if text matches any pattern"""
        for pattern in patterns:
            if re.search(pattern, text):
                return True
        return False
    
    def _check_faqs(self, text: str) -> Optional[str]:
        """Check if message matches FAQ patterns"""
        for faq_type, faq_data in self.faqs.items():
            if self._match_patterns(text, faq_data['patterns']):
                return faq_type
        return None
    
    def _extract_entities(self, text: str) -> Dict[str, any]:
        """Extract entities from text"""
        entities = {}
        
        # Extract product type
        for product_en, variants in self.product_types.items():
            if any(variant in text for variant in variants):
                entities['product_type'] = variants[0]
                entities['product_type_en'] = product_en
                break
        
        # Extract category
        for category, variants in self.categories.items():
            if any(variant.lower() in text for variant in variants):
                entities['category'] = variants[0]
                entities['category_ar'] = category
                break
        
        # Extract colors
        colors = []
        colors_en = []
        for color_ar, variants in self.colors.items():
            if any(variant in text for variant in variants):
                colors.append(color_ar)
                colors_en.append(variants[0])
        if colors:
            entities['colors'] = colors
            entities['colors_en'] = colors_en
        
        # Extract materials
        for material_ar, variants in self.materials.items():
            if any(variant in text for variant in variants):
                entities['material'] = material_ar
                entities['material_en'] = variants[0]
                break
        
        # Extract sizes
        for size_ar, variants in self.sizes.items():
            if any(variant.lower() in text for variant in variants):
                entities['size'] = size_ar
                entities['size_en'] = variants[0]
                break
        
        return entities
    
    def get_faq_response(self, faq_type: str) -> str:
        """Get FAQ response by type"""
        return self.faqs.get(faq_type, {}).get('response', '')


# Create global instance
intent_handler = EgyptianIntentHandler()
