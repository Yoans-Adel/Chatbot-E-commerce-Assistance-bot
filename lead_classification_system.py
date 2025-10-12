"""
Lead Classification System for BWW Store
تصنيف العملاء تلقائياً حسب سلوكهم وأنماط الشراء
"""
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime
from pathlib import Path
import re

logger = logging.getLogger(__name__)


class CustomerClassifier:
    """نظام تصنيف العملاء حسب أنماط الشراء"""
    
    def __init__(self):
        """تهيئة نظام التصنيف"""
        
        # أنواع العملاء السبعة
        self.customer_types = {
            'scarcity_buyer': {
                'name_ar': 'عميل الندرة',
                'name_en': 'The Scarcity Buyer',
                'description': 'بيدور على حاجة مش متكررة كتير خاصة في الملابس الخروج الحريمي',
                'keywords': [
                    r'فريد|نادر|مميز|خاص|exclusive|limited|unique|rare',
                    r'مش موجود|مش متكرر|حاجة مختلفة|جديد|new arrival',
                    r'ملابس خروج|سهرة|مناسبة|occasion|evening',
                ],
                'behavior_indicators': {
                    'searches_unique': True,
                    'asks_about_availability': True,
                    'interested_in_new': True,
                }
            },
            
            'emotional_buyer': {
                'name_ar': 'عميل العاطفة',
                'name_en': 'The Emotional Buyer',
                'description': 'بيشتري بالشعور مش بالعقل',
                'keywords': [
                    r'عاجبني|حلو|جميل|رائع|حبيت|beautiful|lovely|nice',
                    r'نفسي|عايز|محتاج|أحب|want|love|like',
                    r'شكله حلو|تصميم جميل|يجنن|perfect',
                ],
                'behavior_indicators': {
                    'quick_decisions': True,
                    'uses_emotions': True,
                    'less_comparison': True,
                }
            },
            
            'value_seeker': {
                'name_ar': 'عميل القيمة',
                'name_en': 'The Value Seeker',
                'description': 'بيخاف الفترة تفوته وعاوز يقفل أوردره قبل غيره',
                'keywords': [
                    r'الفترة|العرض|تنتهي|تفوت|expire|limited time|hurry',
                    r'خايف|متردد|عاوز أقفل|close deal|fast',
                    r'قبل|before|سريع|quick|الآن|now',
                ],
                'behavior_indicators': {
                    'urgency_in_messages': True,
                    'fears_missing_out': True,
                    'wants_to_close_fast': True,
                }
            },
            
            'loyal_buyer': {
                'name_ar': 'عميل الولاء',
                'name_en': 'The Loyal Buyer',
                'description': 'رجع يشتري مننا مرة تانية',
                'keywords': [
                    r'تاني|مرة تانية|again|رجعت|عميل قديم|previous',
                    r'زي المرة اللي فاتت|like before|same as',
                    r'كنت اشتريت|bought before|previous order',
                ],
                'behavior_indicators': {
                    'repeat_customer': True,
                    'references_past': True,
                    'trusts_brand': True,
                }
            },
            
            'logical_buyer': {
                'name_ar': 'عميل المنطق',
                'name_en': 'The Logical Buyer',
                'description': 'بيحسبها بالعقل، يحب التفاصيل والمواصفات الفنية',
                'keywords': [
                    r'مواصفات|specifications|details|تفاصيل',
                    r'خامة|material|quality|جودة',
                    r'مقاس|size|قياس|measurements',
                    r'ضمان|warranty|كفالة|guarantee',
                    r'سعر|price|كام|تمن|cost',
                ],
                'behavior_indicators': {
                    'asks_many_questions': True,
                    'wants_details': True,
                    'compares_products': True,
                    'slow_decision': True,
                }
            },
            
            'bargain_hunter': {
                'name_ar': 'عميل التوفير',
                'name_en': 'The Bargain Hunter',
                'description': 'بيدور على عروض ١٩٩ و ٩٩ وبيتفاعل مع العروض بس',
                'keywords': [
                    r'عرض|offer|deal|promotion|تخفيض',
                    r'١٩٩|٩٩|خصم|discount|sale',
                    r'أرخص|cheaper|أقل سعر|lowest price',
                    r'كوبون|coupon|promo|code',
                ],
                'behavior_indicators': {
                    'price_sensitive': True,
                    'searches_deals': True,
                    'mentions_price_often': True,
                }
            },
            
            'hesitant_buyer': {
                'name_ar': 'عميل التردد',
                'name_en': 'The Hesitant Buyer',
                'description': 'بيأكد أوردر وبيكنسله في نفس الشات',
                'keywords': [
                    r'مش متأكد|not sure|maybe|ممكن',
                    r'كنسل|cancel|ألغي|تراجع|changed mind',
                    r'مستنى|waiting|thinking|هفكر',
                    r'خليني أشوف|let me think|give me time',
                ],
                'behavior_indicators': {
                    'changes_mind': True,
                    'asks_repeatedly': True,
                    'uncertain_language': True,
                    'long_decision_time': True,
                }
            }
        }
    
    def classify_customer(self, conversation_history: List[Dict], 
                         customer_data: Dict) -> Dict:
        """
        تصنيف العميل حسب المحادثات والسلوك
        
        Args:
            conversation_history: سجل المحادثات
            customer_data: بيانات العميل
            
        Returns:
            تصنيف العميل مع النقاط والثقة
        """
        scores = {}
        
        # تحليل المحادثات
        for customer_type, type_data in self.customer_types.items():
            score = 0
            
            # فحص الكلمات المفتاحية
            for message in conversation_history:
                text = message.get('message', '').lower()
                
                for keyword_pattern in type_data['keywords']:
                    if re.search(keyword_pattern, text, re.IGNORECASE):
                        score += 10
            
            # فحص السلوكيات
            behaviors = type_data['behavior_indicators']
            
            # عميل الولاء - فحص الطلبات السابقة
            if customer_type == 'loyal_buyer':
                previous_orders = customer_data.get('order_count', 0)
                if previous_orders > 0:
                    score += 50
                if previous_orders > 2:
                    score += 30
            
            # عميل التردد - فحص عدد مرات إلغاء الطلب
            if customer_type == 'hesitant_buyer':
                cancelled_orders = customer_data.get('cancelled_orders', 0)
                if cancelled_orders > 0:
                    score += 40
                
                # فحص التردد في المحادثة
                if len(conversation_history) > 10:
                    score += 20
            
            # عميل التوفير - فحص البحث عن الأسعار
            if customer_type == 'bargain_hunter':
                price_queries = sum(1 for msg in conversation_history 
                                   if any(word in msg.get('message', '').lower() 
                                         for word in ['سعر', 'كام', 'price', 'عرض']))
                score += price_queries * 15
            
            # عميل المنطق - فحص عدد الأسئلة
            if customer_type == 'logical_buyer':
                questions = sum(1 for msg in conversation_history 
                              if '؟' in msg.get('message', '') or '?' in msg.get('message', ''))
                score += questions * 5
                
                detail_queries = sum(1 for msg in conversation_history 
                                    if any(word in msg.get('message', '').lower() 
                                          for word in ['مواصفات', 'تفاصيل', 'خامة', 'مقاس']))
                score += detail_queries * 20
            
            scores[customer_type] = score
        
        # اختيار التصنيف الأعلى
        if not scores or max(scores.values()) == 0:
            return None
        
        best_type = max(scores, key=scores.get)
        best_score = scores[best_type]
        
        # حساب نسبة الثقة
        total_score = sum(scores.values())
        confidence = (best_score / total_score * 100) if total_score > 0 else 0
        
        classification = {
            'customer_type': best_type,
            'name_ar': self.customer_types[best_type]['name_ar'],
            'name_en': self.customer_types[best_type]['name_en'],
            'description': self.customer_types[best_type]['description'],
            'confidence': round(confidence, 2),
            'score': best_score,
            'all_scores': scores,
            'classified_at': datetime.now().isoformat()
        }
        
        logger.info(f"✅ تصنيف العميل: {classification['name_ar']} (ثقة: {confidence:.1f}%)")
        
        return classification
    
    def get_personalized_message(self, customer_type: str, context: str = 'greeting') -> str:
        """
        الحصول على رسالة مخصصة حسب نوع العميل
        
        Args:
            customer_type: نوع العميل
            context: سياق الرسالة (greeting, offer, closing)
            
        Returns:
            رسالة مخصصة
        """
        messages = {
            'scarcity_buyer': {
                'greeting': "أهلاً! عندنا تشكيلة فريدة ومميزة من الملابس 🌟",
                'offer': "العرض ده محدود وحصري! متفوتش الفرصة ⏰",
                'closing': "المنتج ده بيختفي بسرعة! احجزه دلوقتي 🔥"
            },
            'emotional_buyer': {
                'greeting': "أهلاً! هتلاقي منتجات حلوة جداً هتعجبك 💕",
                'offer': "شوف المنتج الجميل ده! هتحبه 😍",
                'closing': "أكيد هيعجبك! اطلبه دلوقتي 💖"
            },
            'value_seeker': {
                'greeting': "أهلاً! عندنا عروض مميزة وقيمة حقيقية 💎",
                'offer': "العرض ده لفترة محدودة! استفيد دلوقتي ⏰",
                'closing': "متضيعش الفرصة! الكمية محدودة 🏃"
            },
            'loyal_buyer': {
                'greeting': "أهلاً تاني! سعداء بعودتك 🎉",
                'offer': "عرض خاص للعملاء المميزين زيك 👑",
                'closing': "شكراً لثقتك فينا دايماً! نستناك تاني 💙"
            },
            'logical_buyer': {
                'greeting': "أهلاً! معانا كل التفاصيل والمواصفات اللي تحتاجها 📋",
                'offer': "المنتج ده بجودة عالية وضمان، اطلع على المواصفات ✅",
                'closing': "كل التفاصيل واضحة ومضمونة، تقدر تطلب بثقة 🛡️"
            },
            'bargain_hunter': {
                'greeting': "أهلاً! عندنا أحسن العروض والأسعار 🏷️",
                'offer': "خصم خاص! ٩٩ جنيه بس لفترة محدودة 💰",
                'closing': "السعر ده مش هيتكرر! اطلب دلوقتي 🎯"
            },
            'hesitant_buyer': {
                'greeting': "أهلاً! خد وقتك وشوف كل المنتجات براحتك 😊",
                'offer': "معانا معاينة قبل الاستلام ودفع عند الاستلام 🛡️",
                'closing': "متقلقش! تقدر تعاين المنتج الأول قبل الدفع ✅"
            }
        }
        
        return messages.get(customer_type, {}).get(context, "أهلاً بيك! 👋")
    
    def suggest_products_for_type(self, customer_type: str, products: List[Dict]) -> List[Dict]:
        """
        اقتراح منتجات مناسبة حسب نوع العميل
        
        Args:
            customer_type: نوع العميل
            products: قائمة المنتجات المتاحة
            
        Returns:
            قائمة منتجات مرتبة حسب الأولوية
        """
        if customer_type == 'scarcity_buyer':
            # المنتجات الفريدة والجديدة
            return sorted(products, 
                         key=lambda p: (p.get('is_new_arrival', False), 
                                       -p.get('stock_quantity', 0)), 
                         reverse=True)
        
        elif customer_type == 'bargain_hunter':
            # المنتجات المخفضة
            return sorted(products, 
                         key=lambda p: p.get('discount_percentage', 0), 
                         reverse=True)
        
        elif customer_type == 'logical_buyer':
            # المنتجات عالية التقييم
            return sorted(products, 
                         key=lambda p: p.get('rating', 0), 
                         reverse=True)
        
        else:
            # المنتجات الأكثر مبيعاً
            return sorted(products, 
                         key=lambda p: p.get('sold_count', 0), 
                         reverse=True)


# إنشاء نسخة عامة
customer_classifier = CustomerClassifier()


if __name__ == "__main__":
    # اختبار النظام
    test_conversation = [
        {"message": "عندكم عروض؟"},
        {"message": "بكام المنتج ده؟"},
        {"message": "فيه أرخص منه؟"},
        {"message": "عندكم كود خصم؟"}
    ]
    
    test_customer = {
        "order_count": 0,
        "cancelled_orders": 0
    }
    
    result = customer_classifier.classify_customer(test_conversation, test_customer)
    print(f"✅ نوع العميل: {result['name_ar']}")
    print(f"📊 الثقة: {result['confidence']}%")
    print(f"💬 رسالة مخصصة: {customer_classifier.get_personalized_message(result['customer_type'], 'greeting')}")
