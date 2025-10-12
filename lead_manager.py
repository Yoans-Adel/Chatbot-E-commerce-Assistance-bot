"""
Lead Management System
Tracks customer stages and labels for better customer relationship management
"""
from typing import Dict, List, Optional
from datetime import datetime
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_LEADS_PATH = BASE_DIR / "data" / "leads.json"


class LeadStage:
    """Lead stage constants"""
    NEW = "New"
    INTAKE = "Intake"
    INTERESTED = "Interested"
    QUALIFIED = "Qualified"
    IN_PROGRESS = "In-Progress"
    CONVERTED = "Converted"
# Lead stages for tracking
LEAD_STAGES = [
    "New",
    "Intake",
    "Interested",
    "Qualified",
    "In-Progress",
    "Converted"
]



class LeadLabel:
    """Lead label constants"""
    HOT = "Hot Lead"
    WARM = "Warm Lead"
    ANNOYING = "Annoying"
    JOMLA = "جمله"
    KETAAI = "قطاعي"
    NEW_CUSTOMER = "New Customer"
    GOVERNORATE = "المحافظه"
    SCARCITY_BUYER = "عميل الندرة (The Scarcity Buyer)"
    EMOTIONAL_BUYER = "عميل العاطفة (The Emotional Buyer)"
    VALUE_SEEKER = "عميل القيمة (The Value Seeker)"
    LOYAL_BUYER = "عميل الولاء (The Loyal Buyer)"
    LOGICAL_BUYER = "عميل المنطق (The Logical Buyer)"
    BARGAIN_HUNTER = "عميل التوفير (The Bargain Hunter)"
    HESITANT_BUYER = "عميل التردد (The Hesitant Buyer)"
# Lead labels for segmentation
LEAD_LABELS = [
    "Hot Lead",
    "Warm Lead",
    "Annoying",
    "جمله",
    "قطاعي",
    "New Customer",
    "المحافظه",
    # Customer types
    "عميل الندرة (The Scarcity Buyer)",
    "عميل العاطفة (The Emotional Buyer)",
    "عميل القيمة (The Value Seeker)",
    "عميل الولاء (The Loyal Buyer)",
    "عميل المنطق (The Logical Buyer)",
    "عميل التوفير (The Bargain Hunter)",
    "عميل التردد (The Hesitant Buyer)"
]


class LeadManager:
    """Manages customer leads and their stages."""

    def __init__(self, storage_path: Optional[str] = None):
        """Initialize lead manager with optional custom storage path."""
        self.storage_path = Path(storage_path) if storage_path else DEFAULT_LEADS_PATH
        self.leads = self._load_leads()
    
    def _load_leads(self) -> Dict:
        """Load leads from storage"""
        if self.storage_path.exists():
            try:
                with self.storage_path.open('r', encoding='utf-8') as file_handle:
                    return json.load(file_handle)
            except Exception as exc:
                print(f"Error loading leads from {self.storage_path}: {exc}")
                return {}
        return {}
    
    def _save_leads(self):
        """Save leads to storage"""
        try:
            with self.storage_path.open('w', encoding='utf-8') as file_handle:
                json.dump(self.leads, file_handle, ensure_ascii=False, indent=2)
        except Exception as exc:
            print(f"Error saving leads to {self.storage_path}: {exc}")
    
    def create_lead(self, user_id: str, name: str = None, 
                   platform: str = None, source: str = None) -> Dict:
        """
        Create a new lead
        
        Args:
            user_id: Unique user identifier
            name: Customer name (optional)
            platform: Platform (facebook, instagram, whatsapp)
            source: Source (ad, comment, direct)
            
        Returns:
            Lead data dictionary
        """
        if user_id in self.leads:
            return self.leads[user_id]
        
        lead = {
            'user_id': user_id,
            'name': name,
            'platform': platform,
            'source': source,
            'stage': LeadStage.NEW,
            'labels': [],
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
            'interaction_count': 0,
            'last_message': None,
            'notes': []
        }
        
        self.leads[user_id] = lead
        self._save_leads()
        return lead
    
    def get_lead(self, user_id: str) -> Optional[Dict]:
        """
        Get lead information
        
        Args:
            user_id: User identifier
            
        Returns:
            Lead data or None
        """
        return self.leads.get(user_id)
    
    def update_stage(self, user_id: str, stage: str):
        """
        Update lead stage
        
        Args:
            user_id: User identifier
            stage: New stage
        """
        if user_id not in self.leads:
            self.create_lead(user_id)
        
        self.leads[user_id]['stage'] = stage
        self.leads[user_id]['updated_at'] = datetime.now().isoformat()
        self._save_leads()
    
    def add_label(self, user_id: str, label: str):
        """
        Add label to lead
        
        Args:
            user_id: User identifier
            label: Label to add
        """
        if user_id not in self.leads:
            self.create_lead(user_id)
        
        if label not in self.leads[user_id]['labels']:
            self.leads[user_id]['labels'].append(label)
            self.leads[user_id]['updated_at'] = datetime.now().isoformat()
            self._save_leads()
    
    def remove_label(self, user_id: str, label: str):
        """
        Remove label from lead
        
        Args:
            user_id: User identifier
            label: Label to remove
        """
        if user_id in self.leads and label in self.leads[user_id]['labels']:
            self.leads[user_id]['labels'].remove(label)
            self.leads[user_id]['updated_at'] = datetime.now().isoformat()
            self._save_leads()
    
    def record_interaction(self, user_id: str, message: str = None):
        """
        Record customer interaction
        
        Args:
            user_id: User identifier
            message: Last message content
        """
        if user_id not in self.leads:
            self.create_lead(user_id)
        
        self.leads[user_id]['interaction_count'] += 1
        self.leads[user_id]['last_message'] = message
        self.leads[user_id]['updated_at'] = datetime.now().isoformat()
        
        # Auto-label based on interaction patterns
        count = self.leads[user_id]['interaction_count']
        
        # Label as annoying if too many interactions without progress
        if count > 10 and self.leads[user_id]['stage'] == LeadStage.NEW:
            self.add_label(user_id, LeadLabel.ANNOYING)
        
        self._save_leads()
    
    def add_note(self, user_id: str, note: str):
        """
        Add note to lead
        
        Args:
            user_id: User identifier
            note: Note content
        """
        if user_id not in self.leads:
            self.create_lead(user_id)
        
        self.leads[user_id]['notes'].append({
            'timestamp': datetime.now().isoformat(),
            'note': note
        })
        self._save_leads()
    
    def get_leads_by_stage(self, stage: str) -> List[Dict]:
        """
        Get all leads in a specific stage
        
        Args:
            stage: Lead stage
            
        Returns:
            List of leads
        """
        return [
            lead for lead in self.leads.values()
            if lead.get('stage') == stage
        ]
    
    def get_leads_by_label(self, label: str) -> List[Dict]:
        """
        Get all leads with a specific label
        
        Args:
            label: Lead label
            
        Returns:
            List of leads
        """
        return [
            lead for lead in self.leads.values()
            if label in lead.get('labels', [])
        ]
    
    def get_leads_by_platform(self, platform: str) -> List[Dict]:
        """
        Get all leads from a specific platform
        
        Args:
            platform: Platform name
            
        Returns:
            List of leads
        """
        return [
            lead for lead in self.leads.values()
            if lead.get('platform') == platform
        ]
    
    def get_statistics(self) -> Dict:
        """
        Get lead statistics
        
        Returns:
            Statistics dictionary
        """
        total_leads = len(self.leads)
        
        if total_leads == 0:
            return {
                'total_leads': 0,
                'by_stage': {},
                'by_label': {},
                'by_platform': {}
            }
        
        # Count by stage
        by_stage = {}
        for lead in self.leads.values():
            stage = lead.get('stage', 'unknown')
            by_stage[stage] = by_stage.get(stage, 0) + 1
        
        # Count by label
        by_label = {}
        for lead in self.leads.values():
            for label in lead.get('labels', []):
                by_label[label] = by_label.get(label, 0) + 1
        
        # Count by platform
        by_platform = {}
        for lead in self.leads.values():
            platform = lead.get('platform', 'unknown')
            by_platform[platform] = by_platform.get(platform, 0) + 1
        
        return {
            'total_leads': total_leads,
            'by_stage': by_stage,
            'by_label': by_label,
            'by_platform': by_platform
        }
