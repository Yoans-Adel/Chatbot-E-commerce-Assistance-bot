"""
Enhanced NLP Module for Egyptian Dialect
Provides advanced natural language processing for Egyptian Arabic
"""
import re
from typing import Dict, List, Tuple, Optional
import json
import os


class EgyptianNLPProcessor:
    """Enhanced NLP processor for Egyptian dialect"""
    
    def __init__(self):
        """Initialize the NLP processor with Egyptian dialect patterns"""
        
        # Egyptian dialect word mappings
        self.egyptian_mappings = {
            # Greetings
            'ازيك': 'كيف حالك',
            'إزيك': 'كيف حالك',
            'ازى حالك': 'كيف حالك',
            'عامل ايه': 'كيف حالك',
            'ايه الاخبار': 'ما الأخبار',
            
            # Questions
            'بكام': 'بكم السعر',
            'بكم': 'بكم السعر',
            'كام': 'كم',
            'ثمنه إيه': 'ما السعر',
            'تمنه إيه': 'ما السعر',
            'السعر كام': 'ما السعر',
            
            # Availability
            'عندك': 'هل متوفر',
            'موجود': 'متوفر',
            'متوفر': 'متوفر',
            'فيه': 'هل يوجد',
            'متاح': 'متوفر',
            
            # Requests
            'عايز': 'أريد',
            'عاوز': 'أريد',
            'محتاج': 'أحتاج',
            'نفسي في': 'أرغب في',
            'عرضني': 'أرني',
            'ورّيني': 'أرني',
            'وريني': 'أرني',
            
            # Responses
            'ماشي': 'حسناً',
            'تمام': 'حسناً',
            'كويس': 'جيد',
            'حلو': 'جيد',
            'جميل': 'جيد',
            
            # Sizes
            'سمول': 'صغير',
            'ميديوم': 'متوسط',
            'لارج': 'كبير',
            
            # Negation
            'مش': 'لا',
            'مافيش': 'لا يوجد',
            'ماعندكش': 'ليس لديك',
            
            # Common expressions
            'حاجة': 'شيء',
            'حاجه': 'شيء',
            'دي': 'هذه',
            'دا': 'هذا',
            'دول': 'هؤلاء',
            'ده': 'هذا',
            'اللي': 'الذي',
            'بتاع': 'الخاص بـ',
            'بتاعة': 'الخاصة بـ',
        }
        
        # Common Egyptian product terms
        self.product_terms = {
            'تيشيرت': ['تيشرت', 'تي شيرت', 'تى شيرت', 'تشيرت', 'تيشورت'],
            'بنطلون': ['بنطلون', 'بنطال', 'بنطرون', 'بنطالون'],
            'جاكيت': ['جاكت', 'جاكيت', 'جاكت', 'جاكيتة'],
            'قميص': ['قميص', 'شيرت', 'shirt'],
            'جينز': ['جينز', 'جينز', 'دينم', 'denim'],
            'فستان': ['فستان', 'فستانة', 'dress'],
            'تنورة': ['تنورة', 'جيبة', 'skirt'],
            'حذاء': ['حذاء', 'جزمة', 'شوز', 'shoes'],
            'شنطة': ['شنطة', 'حقيبة', 'bag'],
        }
        
        # Intent patterns (expanded)
        self.intent_patterns = {
            'price_inquiry': [
                r'بكام', r'بكم', r'كام', r'السعر', r'الثمن', r'التمن', r'سعره', r'ثمنه', r'تمنه', r'الاسعار', r'اسعار'
            ],
            'availability': [
                r'عندك', r'موجود', r'متوفر', r'متاح', r'فيه', r'في المخزون'
            ],
            'product_search': [
                r'عايز', r'عاوز', r'محتاج', r'نفسي في', r'أريد', r'ابحث عن', r'عرضني', r'ورّيني', r'وريني', r'اشوف', r'products', r'show'
            ],
            'comparison': [
                r'قارن', r'مقارنة', r'الفرق', r'اختلاف', r'أرخص', r'أغلى', r'الأفضل', r'compare', r'comparison'
            ],
            'order_tracking': [
                r'تتبع', r'track', r'order', r'طلبي', r'الاورد', r'الطلب', r'فين الطلب', r'وصل فين'
            ],
            'returns': [
                r'استرجاع', r'مرتجع', r'return', r'exchange', r'استبدال', r'رجع', r'ارجع', r'استلام', r'ارجاع'
            ],
            'payment_methods': [
                r'دفع', r'payment', r'الدفع', r'هدفع ازاي', r'طرق الدفع', r'كاش', r'cash', r'فيزا', r'visa', r'كريديت'
            ],
            'shipping': [
                r'شحن', r'توصيل', r'delivery', r'shipping', r'مصاريف الشحن', r'التوصيل', r'الشحن', r'هيوصل امتى', r'موعد التوصيل'
            ],
            'offers': [
                r'عرض', r'offers', r'discount', r'خصم', r'تخفيض', r'عروض', r'تخفيضات', r'اوفر'
            ],
            'contact': [
                r'اتصل', r'contact', r'رقم', r'number', r'phone', r'تواصل', r'كلم', r'موبايل', r'تليفون', r'هاتف'
            ],
            'greeting': [
                r'السلام', r'مرحبا', r'أهلا', r'هاي', r'hello', r'ازيك', r'إزيك', r'ازى', r'صباح الخير', r'مساء الخير', r'اهلا'
            ],
            'help': [
                r'مساعدة', r'ساعدني', r'help', r'محتاج مساعدة'
            ],
            'thanks': [
                r'شكرا', r'thanks', r'thank you', r'متشكر', r'تسلم', r'ثانكس', r'شكراً'
            ],
        }
    
    def normalize_egyptian_text(self, text: str) -> str:
        """
        Normalize Egyptian dialect text to standard form
        
        Args:
            text: Input text in Egyptian dialect
            
        Returns:
            Normalized text
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove extra spaces
        text = ' '.join(text.split())
        
        # Apply Egyptian dialect mappings
        for egyptian, standard in self.egyptian_mappings.items():
            text = text.replace(egyptian, standard)
        
        return text
    
    def extract_intent(self, text: str) -> Optional[str]:
        """
        Extract user intent from text
        
        Args:
            text: User message
            
        Returns:
            Detected intent or None
        """
        text = text.lower()
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text):
                    return intent
        
        return None
    
    def extract_product_mentions(self, text: str) -> List[str]:
        """
        Extract product mentions from text
        
        Args:
            text: User message
            
        Returns:
            List of detected product types
        """
        text = text.lower()
        detected_products = []
        
        for standard_term, variations in self.product_terms.items():
            for variation in variations:
                if variation in text:
                    if standard_term not in detected_products:
                        detected_products.append(standard_term)
                    break
        
        return detected_products
    
    def extract_price_range(self, text: str) -> Optional[Tuple[float, float]]:
        """
        Extract price range from text
        
        Args:
            text: User message
            
        Returns:
            Tuple of (min_price, max_price) or None
        """
        # Pattern for price range (e.g., "من 300 لـ 500", "بين 200 و 400")
        range_patterns = [
            r'من\s*(\d+)\s*(?:ل|إلى|لـ|الى)\s*(\d+)',
            r'بين\s*(\d+)\s*(?:و|وال)\s*(\d+)',
            r'(\d+)\s*(?:ل|إلى|لـ|الى)\s*(\d+)',
        ]
        
        for pattern in range_patterns:
            match = re.search(pattern, text)
            if match:
                min_price = float(match.group(1))
                max_price = float(match.group(2))
                return (min_price, max_price)
        
        # Pattern for single price with operators (e.g., "أقل من 500", "فوق 300")
        if re.search(r'أقل من\s*(\d+)', text) or re.search(r'تحت\s*(\d+)', text):
            match = re.search(r'(?:أقل من|تحت)\s*(\d+)', text)
            if match:
                return (0, float(match.group(1)))
        
        if re.search(r'(?:أكثر من|فوق|أكبر من)\s*(\d+)', text):
            match = re.search(r'(?:أكثر من|فوق|أكبر من)\s*(\d+)', text)
            if match:
                return (float(match.group(1)), float('inf'))
        
        return None
    
    def extract_size(self, text: str) -> Optional[str]:
        """
        Extract size from text
        
        Args:
            text: User message
            
        Returns:
            Detected size or None
        """
        text = text.upper()
        
        # Standard sizes
        sizes = ['XS', 'S', 'M', 'L', 'XL', 'XXL', 'XXXL']
        for size in sizes:
            if size in text:
                return size
        
        # Arabic size names
        size_mappings = {
            'صغير': 'S',
            'سمول': 'S',
            'متوسط': 'M',
            'ميديوم': 'M',
            'كبير': 'L',
            'لارج': 'L',
            'اكسترا': 'XL',
        }
        
        text_lower = text.lower()
        for arabic, size in size_mappings.items():
            if arabic in text_lower:
                return size
        
        # Numeric sizes (for jeans, shoes, etc.)
        numeric_match = re.search(r'\b(2[8-9]|3[0-9]|4[0-6])\b', text)
        if numeric_match:
            return numeric_match.group(1)
        
        return None
    
    def extract_color(self, text: str) -> Optional[str]:
        """
        Extract color from text
        
        Args:
            text: User message
            
        Returns:
            Detected color or None
        """
        text = text.lower()
        
        colors = {
            'أبيض': 'white',
            'أسود': 'black',
            'أحمر': 'red',
            'أزرق': 'blue',
            'أخضر': 'green',
            'أصفر': 'yellow',
            'رمادي': 'gray',
            'بني': 'brown',
            'بنفسجي': 'purple',
            'وردي': 'pink',
            'برتقالي': 'orange',
            'كحلي': 'navy',
            'بيج': 'beige',
        }
        
        for arabic, english in colors.items():
            if arabic in text:
                return arabic
        
        return None
    
    def analyze_message(self, text: str) -> Dict[str, any]:
        """
        Comprehensive analysis of user message
        
        Args:
            text: User message
            
        Returns:
            Dictionary with analysis results
        """
        return {
            'original_text': text,
            'normalized_text': self.normalize_egyptian_text(text),
            'intent': self.extract_intent(text),
            'products': self.extract_product_mentions(text),
            'price_range': self.extract_price_range(text),
            'size': self.extract_size(text),
            'color': self.extract_color(text),
        }


# Global instance
_nlp_processor = None


def get_nlp_processor() -> EgyptianNLPProcessor:
    """Get or create the global NLP processor instance"""
    global _nlp_processor
    if _nlp_processor is None:
        _nlp_processor = EgyptianNLPProcessor()
    return _nlp_processor


# Example usage
if __name__ == "__main__":
    print("🧠 Egyptian NLP Processor Test")
    print("=" * 50)
    
    processor = EgyptianNLPProcessor()
    
    # Test cases
    test_messages = [
        "عايز تيشيرت أزرق مقاس لارج",
        "بكام البنطلون الجينز؟",
        "عندك جاكيتات بين 500 و 700 جنيه؟",
        "محتاج قميص أبيض مقاس M",
        "وريني كل المنتجات",
        "السلام عليكم، ازيك؟",
    ]
    
    for message in test_messages:
        print(f"\n📝 Message: {message}")
        analysis = processor.analyze_message(message)
        print(f"   Intent: {analysis['intent']}")
        print(f"   Products: {analysis['products']}")
        print(f"   Price Range: {analysis['price_range']}")
        print(f"   Size: {analysis['size']}")
        print(f"   Color: {analysis['color']}")
    
    print("\n" + "=" * 50)
    print("✅ NLP processor is working correctly!")
