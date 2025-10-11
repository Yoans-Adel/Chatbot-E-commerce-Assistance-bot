"""
Gradio Interface for E-commerce Chatbot
Provides a user-friendly web interface for testing and deploying the chatbot
"""
import gradio as gr
from chatbot_engine import ChatbotEngine
from lead_manager import LeadManager
from recommendation_engine import RecommendationEngine
from database_handler import ProductDatabase
import json
import os
from datetime import datetime

# Initialize components
db = ProductDatabase()
chatbot = ChatbotEngine()
lead_manager = LeadManager()
recommendation_engine = RecommendationEngine(db)

# Store conversation history
conversation_history = {}


def chat_interface(message, history, user_id=None):
    """
    Process user message and return chatbot response
    
    Args:
        message: User's message text
        history: Conversation history (list of tuples)
        user_id: Optional user ID for tracking
        
    Returns:
        Updated history with new message and response
    """
    # Generate user ID if not provided
    if not user_id:
        user_id = f"gradio_user_{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    # Record interaction
    try:
        lead_manager.create_lead(user_id, platform='gradio', source='web_interface')
        lead_manager.record_interaction(user_id, message)
    except Exception as e:
        print(f"Error recording interaction: {e}")
    
    # Process message
    response = chatbot.process_message(user_id, message)
    
    # Extract response text
    response_text = response.get('text', 'عذراً، حدث خطأ في معالجة رسالتك.')
    
    # Record product views if applicable
    if response.get('type') == 'products':
        for product in response.get('products', []):
            try:
                recommendation_engine.record_view(user_id, product.get('product_id'))
            except Exception as e:
                print(f"Error recording product view: {e}")
    
    # Append to history
    history = history or []
    history.append((message, response_text))
    
    return history, history


def get_product_catalog():
    """Get formatted product catalog"""
    products = db.get_all_products()
    
    catalog_text = "📦 **كتالوج المنتجات المتاحة:**\n\n"
    
    for i, product in enumerate(products, 1):
        catalog_text += f"**{i}. {product.get('name', 'N/A')}**\n"
        catalog_text += f"   💰 السعر: {product.get('price', 0)} جنيه\n"
        catalog_text += f"   📁 الفئة: {product.get('category', 'N/A')}\n"
        catalog_text += f"   🆔 الكود: {product.get('product_id', 'N/A')}\n\n"
    
    return catalog_text


def get_faq():
    """Get FAQ information"""
    faq_text = """# الأسئلة الشائعة (FAQ)

## 🛍️ عن المتجر
- **ساعات العمل:** 9 صباحاً - 9 مساءً (أيام الأسبوع)
- **التوصيل:** 3-5 أيام
- **الدفع:** كاش عند الاستلام، فيزا/ماستركارد، فودافون كاش

## 📦 عن الشحن
- **مجاني** للطلبات فوق 500 جنيه
- **50 جنيه** للطلبات أقل من 500 جنيه
- التوصيل متاح في: القاهرة، الجيزة، الإسكندرية، المنصورة، أسيوط

## 🔄 سياسة الاسترجاع
- يمكن استرجاع المنتج خلال **14 يوم**
- بشرط أن يكون بحالته الأصلية مع الإيصال

## 💬 كيف أستخدم البوت؟
- اكتب اسم المنتج الذي تبحث عنه (مثل: "تيشيرت")
- اسأل عن السعر: "بكام؟"
- اطلب مساعدة: "محتاج مساعدة"
"""
    return faq_text


# Create Gradio interface
with gr.Blocks(title="E-commerce Chatbot - بوت التجارة الإلكترونية", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
    # 🤖 بوت التجارة الإلكترونية - E-commerce Chatbot
    
    مساعدك الذكي للتسوق! يفهم اللهجة المصرية ويساعدك في اختيار المنتجات المناسبة.
    
    **جرب أن تسأل:**
    - "عايز تيشيرت قطن"
    - "بكام البنطلون؟"
    - "عندك جاكيتات؟"
    - "محتاج مساعدة"
    """)
    
    with gr.Tab("💬 المحادثة - Chat"):
        chatbot_interface = gr.Chatbot(
            label="محادثة مع البوت",
            height=400,
            bubble_full_width=False
        )
        
        with gr.Row():
            msg_input = gr.Textbox(
                label="اكتب رسالتك هنا",
                placeholder="مثال: عايز تيشيرت أزرق...",
                scale=4
            )
            user_id_input = gr.Textbox(
                label="معرف المستخدم (اختياري)",
                placeholder="user123",
                scale=1
            )
        
        with gr.Row():
            submit_btn = gr.Button("إرسال 📤", variant="primary")
            clear_btn = gr.Button("مسح المحادثة 🗑️")
        
        # Examples
        gr.Examples(
            examples=[
                ["عايز تيشيرت قطن", None],
                ["بكام البنطلون؟", None],
                ["عندك جاكيتات؟", None],
                ["محتاج مساعدة", None],
                ["عايز أشوف كل المنتجات", None],
            ],
            inputs=[msg_input, user_id_input]
        )
        
        # Set up event handlers
        msg_input.submit(
            chat_interface,
            inputs=[msg_input, chatbot_interface, user_id_input],
            outputs=[chatbot_interface, chatbot_interface]
        ).then(
            lambda: "",
            outputs=msg_input
        )
        
        submit_btn.click(
            chat_interface,
            inputs=[msg_input, chatbot_interface, user_id_input],
            outputs=[chatbot_interface, chatbot_interface]
        ).then(
            lambda: "",
            outputs=msg_input
        )
        
        clear_btn.click(lambda: None, outputs=chatbot_interface)
    
    with gr.Tab("📦 كتالوج المنتجات - Product Catalog"):
        catalog_display = gr.Markdown(value=get_product_catalog())
        refresh_catalog_btn = gr.Button("تحديث الكتالوج 🔄")
        refresh_catalog_btn.click(get_product_catalog, outputs=catalog_display)
    
    with gr.Tab("❓ الأسئلة الشائعة - FAQ"):
        gr.Markdown(value=get_faq())
    
    with gr.Tab("ℹ️ معلومات - About"):
        gr.Markdown("""
        ## عن البوت
        
        هذا بوت ذكي لمساعدة العملاء في متجر الملابس الإلكتروني. البوت يفهم:
        
        ### 🎯 القدرات الرئيسية
        - ✅ **اللهجة المصرية**: يفهم العامية المصرية بشكل طبيعي
        - ✅ **البحث عن المنتجات**: يساعدك في إيجاد المنتج المناسب
        - ✅ **معلومات الأسعار**: يعرض الأسعار والمقاسات المتاحة
        - ✅ **توصيات ذكية**: يقترح منتجات بناءً على اهتماماتك
        - ✅ **تتبع الطلبات**: يساعدك في متابعة طلبك
        
        ### 🔧 التقنيات المستخدمة
        - **Python**: لغة البرمجة الأساسية
        - **Natural Language Processing**: لفهم اللغة العربية
        - **Gradio**: واجهة المستخدم
        - **Flask**: API Backend
        
        ### 📱 التكامل مع المنصات
        - Facebook Messenger
        - Instagram Direct Messages
        - WhatsApp Business
        
        ### 🚀 النشر
        يمكن نشر هذا البوت على:
        - Hugging Face Spaces
        - Heroku
        - AWS
        - أي خدمة استضافة تدعم Python
        
        ---
        
        **صُنع بـ ❤️ في مصر**
        """)


# Launch the app
if __name__ == "__main__":
    # Set share=True to create a public link
    # Set server_name="0.0.0.0" to make it accessible from other devices
    demo.launch(
        share=False,
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True
    )
