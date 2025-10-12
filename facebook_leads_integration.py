"""
Facebook Lead Center Integration
تكامل مع مركز العملاء المحتملين في فيسبوك
"""
import json
import logging
import requests
from typing import Dict, List, Optional
from datetime import datetime
from pathlib import Path
import os

logger = logging.getLogger(__name__)


class FacebookLeadsIntegration:
    """تكامل مع Facebook Lead Center"""
    
    def __init__(self, access_token: Optional[str] = None, 
                 page_id: Optional[str] = None):
        """
        تهيئة التكامل مع فيسبوك
        
        Args:
            access_token: Facebook Page Access Token
            page_id: Facebook Page ID
        """
        self.access_token = access_token or os.getenv('FB_PAGE_ACCESS_TOKEN')
        self.page_id = page_id or os.getenv('FB_PAGE_ID')
        
        self.graph_api_url = "https://graph.facebook.com/v18.0"
        
        # تعيين المراحل في فيسبوك
        self.stage_mapping = {
            'intake': 'NEW',
            'qualified': 'QUALIFIED',
            'in_progress': 'IN_PROGRESS',
            'converted': 'CONVERTED'
        }
        
        # تعيين التسميات
        self.label_mapping = {
            'wholesale': 'جملة',
            'retail': 'قطاعي',
            'new_customer': 'عميل جديد',
            'governorate': 'المحافظة'
        }
        
        # أنواع العملاء
        self.customer_type_mapping = {
            'scarcity_buyer': 'عميل الندرة',
            'emotional_buyer': 'عميل العاطفة',
            'value_seeker': 'عميل القيمة',
            'loyal_buyer': 'عميل الولاء',
            'logical_buyer': 'عميل المنطق',
            'bargain_hunter': 'عميل التوفير',
            'hesitant_buyer': 'عميل التردد'
        }
    
    def create_lead(self, lead_data: Dict) -> Optional[str]:
        """
        إنشاء عميل محتمل في Facebook Lead Center
        
        Args:
            lead_data: بيانات العميل المحتمل
            
        Returns:
            Lead ID من فيسبوك أو None في حالة الفشل
        """
        if not self.access_token or not self.page_id:
            logger.error("Facebook credentials not configured")
            return None
        
        try:
            # تجهيز البيانات
            fb_lead_data = {
                'name': lead_data.get('name', 'Unknown'),
                'email': lead_data.get('email', ''),
                'phone': lead_data.get('phone', ''),
                'source': 'Chatbot',
                'created_time': lead_data.get('created_at', datetime.now().isoformat()),
            }
            
            # إضافة المرحلة
            if 'stage' in lead_data:
                fb_lead_data['stage'] = self.stage_mapping.get(
                    lead_data['stage'], 'NEW'
                )
            
            # إضافة التسميات
            if 'labels' in lead_data:
                fb_lead_data['labels'] = [
                    self.label_mapping.get(label, label)
                    for label in lead_data['labels']
                ]
            
            # إضافة نوع العميل
            if 'customer_type' in lead_data:
                fb_lead_data['customer_type'] = self.customer_type_mapping.get(
                    lead_data['customer_type'], lead_data['customer_type']
                )
            
            # إضافة معلومات إضافية
            if 'notes' in lead_data:
                fb_lead_data['notes'] = lead_data['notes']
            
            # إرسال إلى Facebook
            url = f"{self.graph_api_url}/{self.page_id}/leads"
            params = {
                'access_token': self.access_token
            }
            
            response = requests.post(url, params=params, json=fb_lead_data)
            
            if response.status_code == 200:
                result = response.json()
                fb_lead_id = result.get('id')
                logger.info(f"Lead created in Facebook: {fb_lead_id}")
                return fb_lead_id
            else:
                logger.error(f"Failed to create lead: {response.text}")
                return None
        
        except Exception as e:
            logger.error(f"Error creating Facebook lead: {e}")
            return None
    
    def update_lead_stage(self, fb_lead_id: str, stage: str, 
                         reason: str = '') -> bool:
        """
        تحديث مرحلة العميل المحتمل
        
        Args:
            fb_lead_id: Facebook Lead ID
            stage: المرحلة الجديدة (intake, qualified, in_progress, converted)
            reason: سبب التحديث
            
        Returns:
            True في حالة النجاح
        """
        if not self.access_token:
            logger.error("Facebook access token not configured")
            return False
        
        try:
            fb_stage = self.stage_mapping.get(stage, 'NEW')
            
            url = f"{self.graph_api_url}/{fb_lead_id}"
            params = {
                'access_token': self.access_token
            }
            
            data = {
                'stage': fb_stage
            }
            
            if reason:
                data['notes'] = f"Stage update: {reason}"
            
            response = requests.post(url, params=params, json=data)
            
            if response.status_code == 200:
                logger.info(f"Lead {fb_lead_id} stage updated to {fb_stage}")
                return True
            else:
                logger.error(f"Failed to update lead stage: {response.text}")
                return False
        
        except Exception as e:
            logger.error(f"Error updating Facebook lead stage: {e}")
            return False
    
    def add_label(self, fb_lead_id: str, label: str) -> bool:
        """
        إضافة تسمية للعميل المحتمل
        
        Args:
            fb_lead_id: Facebook Lead ID
            label: التسمية المراد إضافتها
            
        Returns:
            True في حالة النجاح
        """
        if not self.access_token:
            logger.error("Facebook access token not configured")
            return False
        
        try:
            fb_label = self.label_mapping.get(label, label)
            
            url = f"{self.graph_api_url}/{fb_lead_id}/labels"
            params = {
                'access_token': self.access_token
            }
            
            data = {
                'label': fb_label
            }
            
            response = requests.post(url, params=params, json=data)
            
            if response.status_code == 200:
                logger.info(f"Label '{fb_label}' added to lead {fb_lead_id}")
                return True
            else:
                logger.error(f"Failed to add label: {response.text}")
                return False
        
        except Exception as e:
            logger.error(f"Error adding Facebook lead label: {e}")
            return False
    
    def add_note(self, fb_lead_id: str, note: str) -> bool:
        """
        إضافة ملاحظة للعميل المحتمل
        
        Args:
            fb_lead_id: Facebook Lead ID
            note: الملاحظة
            
        Returns:
            True في حالة النجاح
        """
        if not self.access_token:
            logger.error("Facebook access token not configured")
            return False
        
        try:
            url = f"{self.graph_api_url}/{fb_lead_id}/notes"
            params = {
                'access_token': self.access_token
            }
            
            data = {
                'message': note,
                'created_time': datetime.now().isoformat()
            }
            
            response = requests.post(url, params=params, json=data)
            
            if response.status_code == 200:
                logger.info(f"Note added to lead {fb_lead_id}")
                return True
            else:
                logger.error(f"Failed to add note: {response.text}")
                return False
        
        except Exception as e:
            logger.error(f"Error adding Facebook lead note: {e}")
            return False
    
    def sync_lead_data(self, lead_data: Dict) -> bool:
        """
        مزامنة بيانات العميل المحتمل بالكامل
        
        Args:
            lead_data: بيانات العميل من النظام المحلي
            
        Returns:
            True في حالة النجاح
        """
        try:
            # إنشاء أو تحديث العميل
            fb_lead_id = lead_data.get('fb_lead_id')
            
            if not fb_lead_id:
                # إنشاء عميل جديد
                fb_lead_id = self.create_lead(lead_data)
                if not fb_lead_id:
                    return False
            else:
                # تحديث المرحلة
                if 'stage' in lead_data:
                    self.update_lead_stage(
                        fb_lead_id, 
                        lead_data['stage'],
                        lead_data.get('stage_reason', '')
                    )
            
            # تحديث التسميات
            if 'labels' in lead_data:
                for label in lead_data['labels']:
                    self.add_label(fb_lead_id, label)
            
            # إضافة نوع العميل كملاحظة
            if 'customer_type' in lead_data and 'customer_confidence' in lead_data:
                customer_type_ar = self.customer_type_mapping.get(
                    lead_data['customer_type'], 
                    lead_data['customer_type']
                )
                note = f"نوع العميل: {customer_type_ar} (ثقة: {lead_data['customer_confidence']:.0%})"
                self.add_note(fb_lead_id, note)
            
            # إضافة معلومات الطلب
            if 'orders' in lead_data and lead_data['orders']:
                last_order = lead_data['orders'][-1]
                order_note = f"آخر طلب: {last_order.get('order_id', 'N/A')} - {last_order.get('total', 0)} جنيه"
                self.add_note(fb_lead_id, order_note)
            
            logger.info(f"Lead data synced successfully: {fb_lead_id}")
            return True
        
        except Exception as e:
            logger.error(f"Error syncing lead data: {e}")
            return False
    
    def get_leads(self, filters: Optional[Dict] = None) -> List[Dict]:
        """
        الحصول على العملاء المحتملين من Facebook
        
        Args:
            filters: فلاتر البحث (stage, labels, etc.)
            
        Returns:
            قائمة العملاء المحتملين
        """
        if not self.access_token or not self.page_id:
            logger.error("Facebook credentials not configured")
            return []
        
        try:
            url = f"{self.graph_api_url}/{self.page_id}/leads"
            params = {
                'access_token': self.access_token,
                'fields': 'id,name,email,phone,stage,labels,created_time'
            }
            
            # إضافة الفلاتر
            if filters:
                if 'stage' in filters:
                    fb_stage = self.stage_mapping.get(filters['stage'])
                    if fb_stage:
                        params['filtering'] = json.dumps([{
                            'field': 'stage',
                            'operator': 'EQUAL',
                            'value': fb_stage
                        }])
            
            response = requests.get(url, params=params)
            
            if response.status_code == 200:
                result = response.json()
                leads = result.get('data', [])
                logger.info(f"Retrieved {len(leads)} leads from Facebook")
                return leads
            else:
                logger.error(f"Failed to get leads: {response.text}")
                return []
        
        except Exception as e:
            logger.error(f"Error getting Facebook leads: {e}")
            return []
    
    def handle_webhook(self, webhook_data: Dict) -> bool:
        """
        معالجة webhook من Facebook
        
        Args:
            webhook_data: بيانات الـ webhook
            
        Returns:
            True في حالة المعالجة الناجحة
        """
        try:
            # التحقق من نوع الحدث
            if webhook_data.get('object') != 'page':
                return False
            
            # معالجة التحديثات
            for entry in webhook_data.get('entry', []):
                for change in entry.get('changes', []):
                    field = change.get('field')
                    value = change.get('value')
                    
                    if field == 'leadgen':
                        # عميل محتمل جديد
                        lead_id = value.get('leadgen_id')
                        logger.info(f"New lead from Facebook: {lead_id}")
                        # يمكن إضافة منطق لمزامنة العميل الجديد
                    
                    elif field == 'lead_update':
                        # تحديث عميل محتمل
                        lead_id = value.get('lead_id')
                        logger.info(f"Lead updated in Facebook: {lead_id}")
                        # يمكن إضافة منطق لمزامنة التحديث
            
            return True
        
        except Exception as e:
            logger.error(f"Error handling Facebook webhook: {e}")
            return False


# إنشاء نسخة عامة
fb_leads = FacebookLeadsIntegration()


if __name__ == "__main__":
    # اختبار النظام
    print("🧪 اختبار تكامل Facebook Lead Center\n")
    
    # بيانات تجريبية
    test_lead = {
        'name': 'أحمد محمد',
        'email': 'ahmed@example.com',
        'phone': '01234567890',
        'stage': 'intake',
        'labels': ['retail', 'new_customer'],
        'customer_type': 'value_seeker',
        'customer_confidence': 0.85,
        'created_at': datetime.now().isoformat()
    }
    
    print("📝 بيانات العميل التجريبي:")
    print(json.dumps(test_lead, indent=2, ensure_ascii=False))
    print("\n" + "="*50 + "\n")
    
    # ملاحظة: للتشغيل الفعلي، يجب تعيين:
    # FB_PAGE_ACCESS_TOKEN و FB_PAGE_ID في متغيرات البيئة
    
    print("⚠️ ملاحظة: للتشغيل الفعلي، يجب تعيين:")
    print("• FB_PAGE_ACCESS_TOKEN")
    print("• FB_PAGE_ID")
    print("\nفي ملف .env أو متغيرات البيئة")
