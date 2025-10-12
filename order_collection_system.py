"""
Order Collection System for BWW Store
نظام جمع بيانات الطلبات مع رسائل مخصصة
"""
import json
import logging
from typing import Dict, List, Optional, Tuple
from datetime import datetime
from pathlib import Path
import re

logger = logging.getLogger(__name__)


class OrderCollector:
    """نظام جمع بيانات الطلب بطريقة تفاعلية"""
    
    def __init__(self):
        """تهيئة نظام جمع الطلبات"""
        
        # تكلفة الشحن الموحدة للقطاعي
        self.shipping_cost_retail = 70  # جنيه
        
        # المحافظات المتاحة للشحن
        self.available_governorates = [
            'القاهرة', 'الجيزة', 'الإسكندرية', 'الشرقية', 'المنوفية',
            'القليوبية', 'البحيرة', 'الدقهلية', 'الغربية', 'كفر الشيخ',
            'دمياط', 'بورسعيد', 'الإسماعيلية', 'السويس', 'شمال سيناء',
            'جنوب سيناء', 'مطروح', 'الفيوم', 'بني سويف', 'المنيا',
            'أسيوط', 'سوهاج', 'قنا', 'الأقصر', 'أسوان', 'البحر الأحمر',
            'الوادي الجديد'
        ]
        
        # البيانات المطلوبة
        self.required_fields = ['name', 'address', 'governorate', 'phone']
        
        # رسالة تأكيد الطلب (كما طلبت الشركة)
        self.confirmation_template = """
علشان نأكد الأوردر ونجهزه للشحن 🚚، محتاجين من حضرتك تبعتلنا البيانات دي:

الاسم  ✍
العنوان بالتفصيل 🏠
المحافظة 📍
رقم التليفون 📞

بعد استلام البيانات هنأكدلك الأوردر ونشحنه على طول ✅.

بناكد علي حضرتك مره اخري

✅ مميزات الشراء أونلاين من خلالنا:
• دفع عند الاستلام 💵
• متاح المعاينة قبل الاستلام 👀
• الشحن موحد {shipping} جنيه لجميع المحافظات 📦
        """.strip()
    
    def start_order_collection(self, cart_items: List[Dict], 
                              customer_type: str = 'retail') -> Dict:
        """
        بدء عملية جمع بيانات الطلب
        
        Args:
            cart_items: المنتجات المراد شراؤها
            customer_type: نوع العميل (retail/wholesale)
            
        Returns:
            معلومات الطلب وحالته
        """
        # حساب الإجمالي
        subtotal = sum(item.get('price', 0) * item.get('quantity', 1) 
                      for item in cart_items)
        
        # إذا كان عميل جملة
        if customer_type == 'wholesale':
            return {
                'status': 'redirect_to_whatsapp',
                'message': self._get_wholesale_message(),
                'requires_whatsapp': True
            }
        
        # عميل قطاعي - جمع البيانات
        shipping = self.shipping_cost_retail
        total = subtotal + shipping
        
        order_data = {
            'order_id': self._generate_order_id(),
            'items': cart_items,
            'subtotal': subtotal,
            'shipping_cost': shipping,
            'total': total,
            'customer_type': customer_type,
            'status': 'collecting_data',
            'collected_fields': {},
            'created_at': datetime.now().isoformat()
        }
        
        # رسالة طلب البيانات
        message = self.confirmation_template.format(shipping=shipping)
        
        return {
            'status': 'collecting_data',
            'order_data': order_data,
            'message': message,
            'next_field': 'name'
        }
    
    def process_field_input(self, order_data: Dict, field: str, 
                           value: str) -> Tuple[bool, str, Optional[str]]:
        """
        معالجة إدخال حقل من البيانات
        
        Args:
            order_data: بيانات الطلب الحالية
            field: الحقل المراد ملئه
            value: القيمة المدخلة
            
        Returns:
            (نجح أم لا, رسالة, الحقل التالي)
        """
        # التحقق من الحقل
        if field == 'name':
            if len(value.strip()) < 3:
                return False, "⚠️ من فضلك أدخل الاسم كامل (3 حروف على الأقل)", 'name'
            
            order_data['collected_fields']['name'] = value.strip()
            return True, "✅ تمام! دلوقتي عايزين العنوان بالتفصيل 🏠", 'address'
        
        elif field == 'address':
            if len(value.strip()) < 10:
                return False, "⚠️ من فضلك أدخل العنوان بالتفصيل (الشارع، المنطقة، العمارة، إلخ)", 'address'
            
            order_data['collected_fields']['address'] = value.strip()
            
            # عرض المحافظات المتاحة
            governorates_list = "\n".join([f"• {gov}" for gov in self.available_governorates])
            message = f"✅ تمام! اختار المحافظة من القائمة دي:\n\n{governorates_list}\n\n📍 اكتب اسم المحافظة:"
            
            return True, message, 'governorate'
        
        elif field == 'governorate':
            # البحث عن المحافظة
            governorate = self._find_governorate(value)
            
            if not governorate:
                return False, f"⚠️ المحافظة '{value}' غير متاحة. من فضلك اختار من القائمة المتاحة.", 'governorate'
            
            order_data['collected_fields']['governorate'] = governorate
            return True, "✅ تمام! أخيراً عايزين رقم التليفون 📞", 'phone'
        
        elif field == 'phone':
            # التحقق من رقم الهاتف
            phone = self._validate_phone(value)
            
            if not phone:
                return False, "⚠️ رقم الهاتف غير صحيح. من فضلك أدخل رقم صحيح (مثال: 01234567890)", 'phone'
            
            order_data['collected_fields']['phone'] = phone
            
            # اكتملت البيانات
            order_data['status'] = 'data_complete'
            order_data['completed_at'] = datetime.now().isoformat()
            
            # رسالة تأكيد نهائية
            confirmation = self._generate_order_confirmation(order_data)
            
            return True, confirmation, None
        
        return False, "⚠️ حقل غير معروف", None
    
    def _find_governorate(self, value: str) -> Optional[str]:
        """البحث عن المحافظة في القائمة المتاحة"""
        value_clean = value.strip().lower()
        
        for gov in self.available_governorates:
            if gov.lower() in value_clean or value_clean in gov.lower():
                return gov
        
        return None
    
    def _validate_phone(self, phone: str) -> Optional[str]:
        """التحقق من صحة رقم الهاتف المصري"""
        # إزالة المسافات والشرطات
        phone_clean = re.sub(r'[\s\-\(\)]', '', phone)
        
        # أنماط الأرقام المصرية المقبولة
        patterns = [
            r'^(002)?01[0125][0-9]{8}$',  # مع أو بدون كود الدولة
            r'^(\+2)?01[0125][0-9]{8}$',
        ]
        
        for pattern in patterns:
            if re.match(pattern, phone_clean):
                # توحيد التنسيق
                if phone_clean.startswith('002'):
                    phone_clean = phone_clean[3:]
                elif phone_clean.startswith('+2'):
                    phone_clean = phone_clean[2:]
                
                return phone_clean
        
        return None
    
    def _generate_order_id(self) -> str:
        """توليد رقم طلب فريد"""
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        return f"ORD-{timestamp}"
    
    def _generate_order_confirmation(self, order_data: Dict) -> str:
        """توليد رسالة تأكيد الطلب النهائية"""
        fields = order_data['collected_fields']
        items = order_data['items']
        
        items_text = "\n".join([
            f"  • {item['name']} - {item['quantity']} × {item['price']} = {item['quantity'] * item['price']} جنيه"
            for item in items
        ])
        
        confirmation = f"""
🎉 **تم تأكيد طلبك بنجاح!**

📝 **رقم الطلب:** {order_data['order_id']}

👤 **البيانات:**
• الاسم: {fields['name']}
• العنوان: {fields['address']}
• المحافظة: {fields['governorate']}
• التليفون: {fields['phone']}

🛍️ **المنتجات:**
{items_text}

💰 **الفاتورة:**
• المجموع: {order_data['subtotal']} جنيه
• الشحن: {order_data['shipping_cost']} جنيه
• **الإجمالي: {order_data['total']} جنيه**

✅ **مميزات طلبك:**
• دفع عند الاستلام 💵
• معاينة قبل الاستلام 👀
• شحن موحد {order_data['shipping_cost']} جنيه 📦

📦 **الشحن:**
هنجهز طلبك ونشحنه خلال 24-48 ساعة.
هنبعتلك رسالة بتفاصيل الشحن ورقم التتبع.

شكراً لثقتك في BWW Store! 💙
        """.strip()
        
        return confirmation
    
    def _get_wholesale_message(self) -> str:
        """رسالة تحويل عميل الجملة"""
        return """
🔔 **عميل جملة**

شكراً لاهتمامك! 

عملاء الجملة عندنا ليهم نظام خاص وأسعار مميزة 💎

عشان نخدمك أحسن خدمة، من فضلك تواصل معانا مباشرة على:

📱 **WhatsApp:** 767028226502871
📞 **تليفون:** 01234567890
📧 **البريد:** wholesale@bww-store.com

فريقنا المتخصص هيساعدك ويعرفك على:
• أسعار الجملة الخاصة
• الكميات المتاحة
• طرق الدفع للجملة
• شروط الشحن للكميات الكبيرة

في انتظار تواصلك! 🤝
        """.strip()
    
    def get_order_summary(self, order_data: Dict) -> str:
        """الحصول على ملخص الطلب"""
        if order_data['status'] == 'collecting_data':
            collected = order_data.get('collected_fields', {})
            remaining = [f for f in self.required_fields if f not in collected]
            
            return f"""
📋 **حالة الطلب:** جمع البيانات
✅ **تم جمع:** {len(collected)} من {len(self.required_fields)}
⏳ **متبقي:** {', '.join(remaining)}
            """.strip()
        
        elif order_data['status'] == 'data_complete':
            return "✅ **حالة الطلب:** تم استكمال البيانات - جاري المعالجة"
        
        else:
            return f"📦 **حالة الطلب:** {order_data['status']}"


# إنشاء نسخة عامة
order_collector = OrderCollector()


if __name__ == "__main__":
    # اختبار النظام
    print("🧪 اختبار نظام جمع بيانات الطلبات\n")
    
    # عربة تسوق تجريبية
    test_cart = [
        {"name": "تيشيرت قطن", "price": 299, "quantity": 2},
        {"name": "بنطلون جينز", "price": 450, "quantity": 1}
    ]
    
    # بدء جمع البيانات
    result = order_collector.start_order_collection(test_cart, 'retail')
    print("📝 رسالة البداية:")
    print(result['message'])
    print("\n" + "="*50 + "\n")
    
    # محاكاة إدخال البيانات
    order_data = result['order_data']
    
    # الاسم
    success, message, next_field = order_collector.process_field_input(
        order_data, 'name', 'أحمد محمد علي'
    )
    print(f"✅ الاسم: {message}\n")
    
    # العنوان
    success, message, next_field = order_collector.process_field_input(
        order_data, 'address', '5 شارع الحرية، المعادي، عمارة 10، شقة 3'
    )
    print(f"✅ العنوان:\n{message}\n")
    
    # المحافظة
    success, message, next_field = order_collector.process_field_input(
        order_data, 'governorate', 'القاهرة'
    )
    print(f"✅ المحافظة: {message}\n")
    
    # الهاتف
    success, message, next_field = order_collector.process_field_input(
        order_data, 'phone', '01234567890'
    )
    print(f"✅ الهاتف:\n{message}\n")
