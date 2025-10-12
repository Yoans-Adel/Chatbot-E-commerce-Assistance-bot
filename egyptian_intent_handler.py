"""
Enhanced Egyptian Arabic Intent Recognition for E-commerce
Comprehensive pattern matching with 17+ intents for BWW Store
"""
import re
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


class EgyptianIntentHandler:
    """Advanced Egyptian Arabic intent recognition for e-commerce"""
    
    def __init__(self):
        """Initialize comprehensive intent patterns and entities"""
        
        # 1. Product search intents
        self.search_patterns = [
            r'عايز|عاوز|محتاج|دور على|ابحث عن|بدور على|نفسي في',
            r'عندك|عندكم|موجود|متوفر|عايز اشتري',
            r'فيه|في|ايه|إيه|اي|أي',
            r'ورين?ي|اعرضل?ي|شوفن?ي|أشوف|اشوف',
            r'كتالوج|منتجات|بضاعة|لبس'
        ]
        
        # 2. Price inquiry intents
        self.price_patterns = [
            r'بكام|بكم|ثمن|سعر|تمن|بيكام|كام سعر',
            r'كام|كم|بكم|ب كام',
            r'غالي|رخيص|تقريب|في حدود',
            r'أرخص|أغلى|أقل سعر|أحسن سعر'
        ]
        
        # 3. Availability check intents
        self.availability_patterns = [
            r'موجود|متوفر|متاح|في المخزن|فاضل|عندك',
            r'خلص|نفذ|مفيش|انتهى',
            r'هيجي امتى|هييجي|هيوصل|هيتوفر',
            r'كمية|قد ايه فاضل'
        ]
        
        # 4. Order status intents
        self.order_patterns = [
            r'طلب|أوردر|اوردر|طلبية',
            r'فين|وين|وصل|جه|جاء|وضع',
            r'استلم|استلام|توصيل|الديليفري',
            r'تتبع|ترقيم|رقم الشحنة|تراك'
        ]
        
        # 5. Complaint/issue intents
        self.complaint_patterns = [
            r'مشكلة|عطلان|باظ|مش شغال|عيب',
            r'غلط|خطأ|مش زي ما طلبت|مختلف',
            r'عايز ارجع|استرجاع|استبدال|كمبلين',
            r'مقاس غلط|لون غلط|معيوب|مكسور'
        ]
        
        # 6. Discount/offer intents
        self.discount_patterns = [
            r'عرض|عروض|تخفيض|تخفيضات|خصم',
            r'اوفر|أوفر|ديل|سيل|تنزيلات',
            r'كود خصم|كوبون|برومو|برومو كود',
            r'فرصة|مناسبة|عيد|خصومات'
        ]
        
        # 7. Comparison intents
        self.comparison_patterns = [
            r'فرق|الفرق بين|مقارنة|احسن|أحسن',
            r'ايه الأفضل|انهي احسن|ايهم|أيهم',
            r'يناسبني|المناسب|الأنسب',
            r'نفس|شبه|مثل|زي'
        ]
        
        # 8. Size/fit intents
        self.size_patterns = [
            r'مقاس|مقاسات|سايز|قياس',
            r'يناسبني|هيظبط معايا|مظبوط|واسع|ضيق',
            r'صغير|كبير|متوسط',
            r'جدول المقاسات|دليل المقاسات'
        ]
        
        # 9. Recommendation intents
        self.recommendation_patterns = [
            r'رشحل?ي|اقترحل?ي|انصحن?ي',
            r'ايه رأيك|ايه اختيارك',
            r'احسن حاجة|الأفضل|ترند',
            r'موضة|مودرن|عصري|جديد'
        ]
        
        # 10. Cart/checkout intents
        self.cart_patterns = [
            r'عربة|عربية|كارت|سلة|السلة',
            r'اضافة|اضيف|حط في|ضيف',
            r'شراء|اشتري|ادفع|الدفع',
            r'اتمام|تأكيد|كونفيرم'
        ]
        
        # 11. Account/login intents
        self.account_patterns = [
            r'حساب|حسابي|اكونت',
            r'تسجيل|دخول|لوج ان|لوجن',
            r'كلمة السر|الباسورد|بيانات',
            r'تعديل|تحديث|تغيير'
        ]
        
        # 12. Wishlist intents
        self.wishlist_patterns = [
            r'مفضلة|المفضلة|ويش ليست',
            r'احفظ|حفظ|سيف',
            r'عايز افتكر|عايز اتذكر',
            r'لاحق|بعدين|عايز اشوفه تاني'
        ]
        
        # 13. Contact/support intents
        self.contact_patterns = [
            r'تواصل|اتصل|كلم|راسل',
            r'خدمة العملاء|الدعم|سبورت',
            r'رقم|تليفون|موبايل|واتس',
            r'فرع|مكان|عنوان|لوكيشن'
        ]
        
        # 14. Review/rating intents
        self.review_patterns = [
            r'تقييم|ريفيو|رأي|آراء',
            r'مراجعة|تجربة|تعليقات',
            r'نجوم|تقييمات|ratings',
            r'حد جرب|حد استخدم'
        ]
        
        # 15. Greeting intents
        self.greeting_patterns = [
            r'^(السلام عليكم|سلام|أهلا|اهلا|صباح الخير|مساء الخير|هاي|هالو|مرحبا)',
            r'^(ازيك|ازيكم|عامل ايه|عاملين ايه|ازي الحال)',
            r'^(يو|هلو|hello|hi)',
        ]
        
        # 16. Farewell intents
        self.farewell_patterns = [
            r'(شكرا|تسلم|ميرسي|مرسي|ثانكس|شكراً)',
            r'(باي|وداعا|سلام|مع السلامة|بيباي)',
            r'(خلاص|كفاية|كده تمام|تمام كده)'
        ]
        
        # Product categories in Egyptian Arabic + English
        self.categories = {
            'رجالي': ["Men's Fashion", 'رجال', 'رجالي', 'للرجال', 'men', 'mens'],
            'حريمي': ["Women's Fashion", 'ستات', 'حريمي', 'للستات', 'نسائي', 'women', 'womens'],
            'أطفال': ["Kids' Fashion", 'أطفال', 'عيال', 'أولاد', 'بنات', 'kids', 'children'],
            'اكسسوارات': ['Accessories', 'اكسسوارات', 'مكملات', 'accessories'],
            'أحذية': ['Shoes', 'أحذية', 'شوز', 'جزم', 'shoes'],
        }
        
        # Expanded product types
        self.product_types = {
            'تيشيرت': ['تيشيرت', 'تي شيرت', 'بلوزة', 'تشيرت', 't-shirt', 'tshirt', 'polo'],
            'بنطلون': ['بنطلون', 'بنطال', 'جينز', 'بنطلون جينز', 'شورت', 'pants', 'trousers', 'jeans'],
            'فستان': ['فستان', 'جلابية', 'جلباب', 'dress'],
            'جاكيت': ['جاكيت', 'جاكت', 'كوت', 'معطف', 'سويت شيرت', 'jacket', 'coat', 'hoodie'],
            'حذاء': ['حذاء', 'شوز', 'شوزة', 'جزمة', 'صندل', 'shoes', 'sneakers', 'boots'],
            'بيجاما': ['بيجاما', 'لبس نوم', 'بيجامة', 'pajama', 'sleepwear'],
            'قميص': ['قميص', 'شيرت', 'shirt'],
            'شورت': ['شورت', 'برمودا', 'shorts'],
            'جوارب': ['جوارب', 'شرابات', 'socks'],
            'حزام': ['حزام', 'بلت', 'belt'],
            'شنطة': ['شنطة', 'حقيبة', 'bag', 'backpack'],
        }
        
        # Expanded colors
        self.colors = {
            'أبيض': ['white', 'أبيض', 'ابيض', 'وايت', 'ناصع'],
            'أسود': ['black', 'أسود', 'اسود', 'بلاك'],
            'أحمر': ['red', 'أحمر', 'احمر', 'ريد', 'قرمزي'],
            'أزرق': ['blue', 'أزرق', 'ازرق', 'بلو', 'كحلي', 'نيلي'],
            'أخضر': ['green', 'أخضر', 'اخضر', 'جرين', 'زيتي'],
            'أصفر': ['yellow', 'أصفر', 'اصفر', 'يلو', 'ليموني'],
            'رمادي': ['gray', 'رمادي', 'جراي', 'سلفر', 'grey'],
            'بني': ['brown', 'بني', 'براون', 'بيج', 'كافيه'],
            'بينك': ['pink', 'بينك', 'وردي', 'بمبي', 'فوشيا'],
            'برتقالي': ['orange', 'برتقالي', 'اورانج'],
            'بنفسجي': ['purple', 'بنفسجي', 'موف', 'violet'],
            'تركواز': ['turquoise', 'تركواز', 'سماوي'],
            'كريمي': ['cream', 'كريمي', 'عاجي', 'ivory'],
        }
        
        # Materials in Egyptian Arabic
        self.materials = {
            'قطن': ['cotton', 'قطن', 'كوتون', 'قطني', 'قطن 100%'],
            'بوليستر': ['polyester', 'بوليستر', 'بوليستير'],
            'حرير': ['silk', 'حرير', 'سيلك'],
            'جينز': ['denim', 'جينز', 'دينم'],
            'صوف': ['wool', 'صوف', 'ول'],
            'كتان': ['linen', 'كتان', 'لينن'],
            'جلد': ['leather', 'جلد', 'ليذر'],
            'شمواه': ['suede', 'شمواه', 'سويد'],
        }
        
        # Sizes in Egyptian Arabic
        self.sizes = {
            'صغير': ['small', 'S', 'صغير', 'سمول'],
            'متوسط': ['medium', 'M', 'متوسط', 'ميديوم'],
            'كبير': ['large', 'L', 'كبير', 'لارج'],
            'اكس لارج': ['XL', 'extra large', 'اكس لارج', 'كبير جدا'],
            'XXL': ['XXL', 'دبل اكس', 'كبير اوي'],
            '2XL': ['2XL', 'XXL'],
            '3XL': ['3XL', 'XXXL'],
        }
        
        # Enhanced FAQ responses
        self.faqs = {
            'shipping': {
                'patterns': [r'توصيل|شحن|الديليفري|هيوصل|هيجي|وقت التوصيل'],
                'response': """
🚚 **التوصيل والشحن:**
- التوصيل في القاهرة والجيزة: 1-2 يوم عمل
- التوصيل للمحافظات: 2-4 أيام عمل
- رسوم التوصيل: 30 جنيه (مجاني للطلبات فوق 500 جنيه)
- يمكنك تتبع طلبك من خلال رقم الشحنة
- التوصيل من 9 صباحاً حتى 9 مساءً
                """
            },
            'return': {
                'patterns': [r'استرجاع|ارجاع|استبدال|ترجيع|رجوع'],
                'response': """
🔄 **سياسة الاسترجاع والاستبدال:**
- يمكنك استرجاع المنتج خلال 14 يوم من الاستلام
- المنتج لازم يكون في حالته الأصلية مع الباركود والفاتورة
- الاستبدال مجاني للمقاسات والألوان
- الاسترجاع يتم في خلال 7-10 أيام عمل
- لو المنتج معيوب، الاستبدال فوري
                """
            },
            'payment': {
                'patterns': [r'دفع|الدفع|الفلوس|بطاقة|كاش|كارت|فيزا'],
                'response': """
💳 **طرق الدفع المتاحة:**
- الدفع عند الاستلام (كاش أو بطاقة للساعي)
- فيزا وماستركارد (أونلاين آمن)
- فوري، فودافون كاش، أورانج كاش
- قسط على فاليو (3-6-12 شهر)
- الدفع آمن 100% ومشفر SSL
                """
            },
            'sizes': {
                'patterns': [r'مقاس|مقاسات|سايز|جدول المقاسات'],
                'response': """
📏 **دليل المقاسات:**

**الملابس:**
- S (صغير): الصدر 85-90 سم
- M (متوسط): الصدر 90-95 سم
- L (كبير): الصدر 95-100 سم
- XL: الصدر 100-105 سم
- XXL: الصدر 105-110 سم

**الأحذية:** نستخدم المقاسات الأوروبية (39-45)

💡 **نصيحة:** لو بين مقاسين، اختار الأكبر
📞 تواصل معانا لو محتاج مساعدة في اختيار المقاس
                """
            },
            'warranty': {
                'patterns': [r'ضمان|جارانتي|كفالة'],
                'response': """
✅ **الضمان والجودة:**
- جميع المنتجات أصلية 100%
- ضمان استبدال للمنتجات المعيبة
- فحص دقيق قبل الشحن
- شهادة الجودة مع كل منتج
                """
            },
            'contact': {
                'patterns': [r'تواصل|اتصل|خدمة العملاء|رقم|تليفون'],
                'response': """
📞 **تواصل معانا:**
- WhatsApp: 767028226502871
- الموبايل: 01234567890
- البريد الإلكتروني: support@bww-store.com
- خدمة العملاء متاحة: 9 ص - 9 م (يومياً)

🏪 **فروعنا:**
- القاهرة: التجمع الخامس
- الجيزة: المهندسين
- الإسكندرية: سموحة
                """
            },
        }
    
    def detect_intent(self, message: str) -> Dict[str, any]:
        """
        Detect user intent from Egyptian Arabic message
        
        Args:
            message: User message in Egyptian Arabic or English
            
        Returns:
            Dictionary containing intent, entities, and confidence
        """
        message_lower = message.lower().strip()
        
        result = {
            'intent': 'unknown',
            'entities': {},
            'confidence': 0.0
        }
        
        # Priority 1: Greetings
        if self._match_patterns(message_lower, self.greeting_patterns):
            result['intent'] = 'greeting'
            result['confidence'] = 0.95
            return result
        
        # Priority 2: Farewells
        if self._match_patterns(message_lower, self.farewell_patterns):
            result['intent'] = 'farewell'
            result['confidence'] = 0.95
            return result
        
        # Priority 3: FAQs (before extracting entities for speed)
        faq_result = self._check_faqs(message_lower)
        if faq_result:
            result['intent'] = 'faq'
            result['faq_type'] = faq_result
            result['confidence'] = 0.9
            return result
        
        # Extract entities for all other intents
        entities = self._extract_entities(message_lower)
        result['entities'] = entities
        
        # Priority 4: Order status (before product search)
        if self._match_patterns(message_lower, self.order_patterns):
            result['intent'] = 'order_status'
            result['confidence'] = 0.85
            return result
        
        # Priority 5: Complaint
        if self._match_patterns(message_lower, self.complaint_patterns):
            result['intent'] = 'complaint'
            result['confidence'] = 0.85
            return result
        
        # Priority 6: Discount inquiry
        if self._match_patterns(message_lower, self.discount_patterns):
            result['intent'] = 'discount_inquiry'
            result['confidence'] = 0.85
            return result
        
        # Priority 7: Comparison
        if self._match_patterns(message_lower, self.comparison_patterns):
            result['intent'] = 'comparison'
            result['confidence'] = 0.8
            return result
        
        # Priority 8: Size inquiry
        if self._match_patterns(message_lower, self.size_patterns):
            result['intent'] = 'size_inquiry'
            result['confidence'] = 0.85
            return result
        
        # Priority 9: Recommendation
        if self._match_patterns(message_lower, self.recommendation_patterns):
            result['intent'] = 'recommendation'
            result['confidence'] = 0.8
            return result
        
        # Priority 10: Cart/checkout
        if self._match_patterns(message_lower, self.cart_patterns):
            result['intent'] = 'cart_action'
            result['confidence'] = 0.85
            return result
        
        # Priority 11: Account
        if self._match_patterns(message_lower, self.account_patterns):
            result['intent'] = 'account_inquiry'
            result['confidence'] = 0.8
            return result
        
        # Priority 12: Wishlist
        if self._match_patterns(message_lower, self.wishlist_patterns):
            result['intent'] = 'wishlist_action'
            result['confidence'] = 0.8
            return result
        
        # Priority 13: Contact
        if self._match_patterns(message_lower, self.contact_patterns):
            result['intent'] = 'contact_inquiry'
            result['confidence'] = 0.85
            return result
        
        # Priority 14: Review
        if self._match_patterns(message_lower, self.review_patterns):
            result['intent'] = 'review_inquiry'
            result['confidence'] = 0.8
            return result
        
        # Priority 15: Availability check
        if self._match_patterns(message_lower, self.availability_patterns):
            result['intent'] = 'availability_check'
            result['confidence'] = 0.85
            return result
        
        # Priority 16: Price inquiry
        if self._match_patterns(message_lower, self.price_patterns):
            result['intent'] = 'price_inquiry'
            result['confidence'] = 0.85
            return result
        
        # Priority 17: Product search (default when entities found)
        if self._match_patterns(message_lower, self.search_patterns) or entities.get('product_type'):
            result['intent'] = 'product_search'
            result['confidence'] = 0.8
            return result
        
        # If entities found but no specific intent matched
        if entities:
            result['intent'] = 'product_search'
            result['confidence'] = 0.7
        
        return result
    
    def _match_patterns(self, text: str, patterns: List[str]) -> bool:
        """Check if text matches any pattern"""
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False
    
    def _check_faqs(self, text: str) -> Optional[str]:
        """Check if message matches FAQ patterns"""
        for faq_type, faq_data in self.faqs.items():
            if self._match_patterns(text, faq_data['patterns']):
                return faq_type
        return None
    
    def _extract_entities(self, text: str) -> Dict[str, any]:
        """Extract all entities from text"""
        entities = {}
        
        # Extract product type
        for product_ar, variants in self.product_types.items():
            if any(variant.lower() in text for variant in variants):
                entities['product_type'] = variants[0]
                entities['product_type_ar'] = product_ar
                break
        
        # Extract category
        for category_ar, variants in self.categories.items():
            if any(variant.lower() in text for variant in variants):
                entities['category'] = variants[0]
                entities['category_ar'] = category_ar
                break
        
        # Extract colors
        colors = []
        colors_en = []
        for color_ar, variants in self.colors.items():
            if any(variant.lower() in text for variant in variants):
                colors.append(color_ar)
                colors_en.append(variants[0])
        if colors:
            entities['colors'] = colors
            entities['colors_en'] = colors_en
        
        # Extract materials
        for material_ar, variants in self.materials.items():
            if any(variant.lower() in text for variant in variants):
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
        if faq_type in self.faqs:
            return self.faqs[faq_type]['response']
        return "عذراً، مفيش معلومات متاحة حالياً. تواصل مع خدمة العملاء للمساعدة."


# Create singleton instance
intent_handler = EgyptianIntentHandler()
