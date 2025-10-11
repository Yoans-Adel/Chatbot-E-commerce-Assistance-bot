"""
Configuration file for E-commerce Chatbot
============================================

This file contains all customizable settings for the chatbot system.
You can modify these values to match your store's requirements.

⚠️ IMPORTANT SECURITY NOTES:
- Never commit sensitive API keys or passwords to version control
- Store sensitive data in .env file instead
- Change default admin password before deployment
- Use strong passwords and API keys in production

📝 CUSTOMIZATION GUIDE:
1. Store Information (STORE_CONFIG) - Update with your store details
2. Products (products.json) - Add your actual product catalog
3. Shipping (SHIPPING_CONFIG) - Configure delivery areas and costs
4. Payment (PAYMENT_METHODS) - Enable/disable payment options
5. Business Hours - Set your operating hours
6. Features (FEATURES) - Enable/disable system features

For more information, see PROJECT_STRUCTURE.md and README.md
"""

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================
# Controls how the system logs information for debugging and monitoring
LOGGING_CONFIG = {
    'level': 'INFO',  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
    'log_file': 'chatbot.log',  # Log file name
    'enable_console': True  # Print logs to console
}

# ============================================================================
# SECURITY CONFIGURATION
# ============================================================================
# Security settings to protect your application
SECURITY_CONFIG = {
    'sanitize_inputs': True,  # Clean user inputs to prevent injection attacks
    'api_key_required': True,  # Require API key for certain endpoints
    'allowed_api_keys': ['your_company_api_key'],  # ⚠️ CHANGE THIS!
    'rate_limit_per_minute': 30,  # Max requests per minute per user
    'enable_cors': True  # Allow cross-origin requests
}

# ============================================================================
# DASHBOARD CONFIGURATION
# ============================================================================
# Settings for the admin dashboard interface
DASHBOARD_CONFIG = {
    'enabled': True,
    'admin_username': 'admin',  # ⚠️ CHANGE THIS!
    'admin_password': 'change_this',  # ⚠️ CHANGE THIS IMMEDIATELY!
    'allow_config_edit': True,  # Allow editing config from dashboard
    'allow_product_edit': True,  # Allow editing products from dashboard
    'allow_offer_edit': True,  # Allow editing offers from dashboard
    'allow_log_view': True  # Allow viewing logs from dashboard
}

# ============================================================================
# NLP ENGINE SELECTION
# ============================================================================
# Choose which NLP engine to use for processing Arabic text
NLP_ENGINE = "egyptian"  # Options: "egyptian" (optimized), "arabic_llm" (advanced)

# ============================================================================
# STORE INFORMATION
# ============================================================================
# Basic information about your store - UPDATE THESE VALUES!
LOGGING_CONFIG = {
    'level': 'INFO',
    'log_file': 'chatbot.log',
    'enable_console': True
}

# Security Configuration
SECURITY_CONFIG = {
    'sanitize_inputs': True,
    'api_key_required': True,
    'allowed_api_keys': ['your_company_api_key'],
    'rate_limit_per_minute': 30,
    'enable_cors': True
}

# Dashboard Configuration
DASHBOARD_CONFIG = {
    'enabled': True,
    'admin_username': 'admin',
    'admin_password': 'change_this',
    'allow_config_edit': True,
    'allow_product_edit': True,
    'allow_offer_edit': True,
    'allow_log_view': True
}
# NLP engine selection
NLP_ENGINE = "egyptian"  # Options: "egyptian", "arabic_llm"

# Store Information
STORE_CONFIG = {
    'name': 'متجر الملابس',
    'name_english': 'Clothing Store',
    'currency': 'جنيه',
    'currency_symbol': 'EGP',
    'support_phone': '01029852985',
    'support_email': 'support@store.com',
    'website': 'https://yourstore.com'
}

# Shipping Configuration
SHIPPING_CONFIG = {
    'free_shipping_threshold': 500,  # Free shipping above this amount
    'shipping_cost': 70,              # Default shipping cost
    'delivery_time_days': (3, 5),     # Delivery time range
    'delivery_areas': [
        'القاهرة',
        'الجيزة',
        'الإسكندرية',
        'المنصورة',
        'أسيوط'
    ]
}

# Payment Methods
PAYMENT_METHODS = {
    'cash_on_delivery': {
        'enabled': True,
        'name_ar': 'كاش عند الاستلام',
        'name_en': 'Cash on Delivery'
    },
    'visa_mastercard': {
        'enabled': True,
        'name_ar': 'فيزا/ماستركارد',
        'name_en': 'Visa/Mastercard'
    },
    'vodafone_cash': {
        'enabled': True,
        'name_ar': 'فودافون كاش',
        'name_en': 'Vodafone Cash',
        'number': '01234567890'
    },
    'bank_transfer': {
        'enabled': False,
        'name_ar': 'تحويل بنكي',
        'name_en': 'Bank Transfer'
    }
}

# Return Policy
RETURN_POLICY = {
    'enabled': True,
    'days': 14,
    'conditions': [
        'المنتج لازم يكون بحالته الأصلية',
        'مع الإيصال الأصلي',
        'لم يتم استخدامه',
        'العبوة الأصلية سليمة'
    ]
}

# Business Hours
BUSINESS_HOURS = {
    'weekdays': '9 صباحاً - 9 مساءً',
    'friday': '2 ظهراً - 9 مساءً',
    'saturday': '9 صباحاً - 9 مساءً'
}

# Chatbot Behavior
CHATBOT_CONFIG = {
    'max_products_per_response': 5,
    'default_language': 'ar',
    'enable_voice_support': True,  # Enabled voice message support
    'enable_image_recognition': False,
    'enable_egyptian_nlp': True,  # Enhanced NLP for Egyptian dialect
    'greeting_message': 'أهلاً وسهلاً! 👋\nإزيك؟ أنا هنا علشان أساعدك في أي حاجة تحتاجها من المنتجات عندنا.\nعايز تعرف حاجة معينة؟',
    'farewell_message': 'شكراً لتواصلك معانا! 🙏\nنتمنى نشوفك قريب.',
    'unknown_message': 'عذراً، مش فاهم قصدك إيه بالظبط 🤔\nممكن توضحلي أكتر؟'
}

# Lead Scoring
LEAD_SCORING = {
    'interaction_threshold_annoying': 10,  # Mark as annoying after X interactions without progress
    'hot_keywords': ['عايز أشتري', 'محتاج دلوقتي', 'هطلب', 'موافق'],
    'cold_keywords': ['مش متأكد', 'هفكر', 'مش دلوقتي', 'غالي'],
}

# Recommendations
RECOMMENDATION_CONFIG = {
    'max_recommendations': 5,
    'similar_category_weight': 0.6,
    'price_range_weight': 0.3,
    'popularity_weight': 0.1
}

# Social Media
SOCIAL_MEDIA = {
    'facebook_page': 'https://facebook.com/yourstore',
    'instagram': '@yourstore',
    'whatsapp': '01234567890',
    'tiktok': '@yourstore'
}

# Offers & Discounts
OFFERS_CONFIG = {
    'buy_2_discount': {
        'enabled': True,
        'discount_percent': 15,
        'message': 'اشتري 2 واحصل على خصم 15%'
    },
    'bulk_discount': {
        'enabled': True,
        'threshold': 1000,
        'discount_percent': 20,
        'message': 'خصم 20% على الطلبات فوق 1000 جنيه'
    }
}

# Product Categories (for better organization)
PRODUCT_CATEGORIES = {
    'T-shirts': {
        'name_ar': 'تيشيرتات',
        'emoji': '👕',
        'description': 'تيشيرتات قطن عالية الجودة'
    },
    'Jeans': {
        'name_ar': 'بناطيل جينز',
        'emoji': '👖',
        'description': 'بناطيل جينز عصرية'
    },
    'Shirts': {
        'name_ar': 'قمصان',
        'emoji': '👔',
        'description': 'قمصان رسمية وكاجوال'
    },
    'Jackets': {
        'name_ar': 'جاكيتات',
        'emoji': '🧥',
        'description': 'جاكيتات للشتاء والخريف'
    }
}

# Size Guide
SIZE_GUIDE = {
    'S': {
        'chest': '90-95 سم',
        'waist': '75-80 سم',
        'description': 'مقاس صغير'
    },
    'M': {
        'chest': '95-100 سم',
        'waist': '80-85 سم',
        'description': 'مقاس متوسط'
    },
    'L': {
        'chest': '100-105 سم',
        'waist': '85-90 سم',
        'description': 'مقاس كبير'
    },
    'XL': {
        'chest': '105-110 سم',
        'waist': '90-95 سم',
        'description': 'مقاس كبير جداً'
    }
}

# API Configuration
API_CONFIG = {
    'rate_limit_per_minute': 60,
    'rate_limit_per_hour': 1000,
    'max_request_size_mb': 5,
    'timeout_seconds': 30
}

# Logging
LOGGING_CONFIG = {
    'level': 'INFO',
    'file': 'logs/chatbot.log',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'max_bytes': 10485760,  # 10MB
    'backup_count': 5
}

# Database
DATABASE_CONFIG = {
    'products_file': 'products.json',
    'leads_file': 'leads.json',
    'orders_file': 'orders.json',
    'interactions_file': 'interactions.json',
    'backup_enabled': True,
    'backup_interval_hours': 24
}

# Feature Flags (enable/disable features)
FEATURES = {
    'product_search': True,
    'product_comparison': True,
    'recommendations': True,
    'order_tracking': True,
    'lead_management': True,
    'faq_system': True,
    'multi_platform': True,
    'analytics': False,
    'voice_messages': True,  # Enabled speech-to-text for voice messages
    'image_recognition': False,
    'egyptian_nlp': True,  # Enhanced Egyptian dialect processing
    'gradio_interface': True,  # Gradio web interface
}

# Notifications
NOTIFICATIONS = {
    'email_enabled': False,
    'sms_enabled': False,
    'push_enabled': False,
    'admin_email': 'admin@store.com',
    'notify_on_new_lead': True,
    'notify_on_new_order': True
}
