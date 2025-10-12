"""
BWW Store API Client
Handles all interactions with the BWW e-commerce API
"""
import requests
from typing import Dict, List, Optional, Any
import logging
from pathlib import Path
import hashlib
from datetime import datetime

# Setup logging
logger = logging.getLogger(__name__)

class BWWAPIClient:
    """Client for BWW Store API integration"""
    
    BASE_URL = "https://api-v1.bww-store.com/api/v1"
    SECRET_KEY = "BwwSecretKey2025"
    
    @staticmethod
    def generate_api_password() -> str:
        """
        Generate dynamic API password using SHA256 hash
        Formula: hash('sha256', 'BwwSecretKey2025', current_UTC_date_hour)
        Example: 2025-10-12 14 UTC -> hash('sha256', 'BwwSecretKey20252025-10-12 14')
        
        IMPORTANT: Uses UTC time, not local time!
        """
        current_time = datetime.utcnow()  # USE UTC TIME!
        date_hour = current_time.strftime('%Y-%m-%d %H')
        combined = f"{BWWAPIClient.SECRET_KEY}{date_hour}"
        api_password = hashlib.sha256(combined.encode()).hexdigest()
        logger.info(f"🔑 Generated API password for UTC time: {date_hour}")
        return api_password
    
    def __init__(self, language: str = "ar"):
        """
        Initialize BWW API Client
        
        Args:
            language: Language for API responses ('ar' for Arabic, 'en' for English)
        """
        self.language = language
        self.session = requests.Session()
        self.session.headers.update(self._get_headers())
    
    def _get_headers(self) -> Dict[str, str]:
        """Get request headers with dynamically generated API password"""
        return {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "X-API-PASSWORD": self.generate_api_password(),
            "Accept-Language": self.language
        }
    
    def filter_products(
        self,
        search: Optional[str] = None,
        product_code: Optional[str] = None,
        colors: Optional[List[str]] = None,
        sizes: Optional[List[str]] = None,
        material: Optional[str] = None,
        sku_code: Optional[str] = None,
        page: int = 1,
        page_size: int = 10
    ) -> Dict[str, Any]:
        """
        Filter products from BWW Store
        
        Args:
            search: Search term for product name
            product_code: Specific product code
            colors: List of colors to filter
            sizes: List of sizes to filter
            material: Material type (e.g., cotton, polyester)
            sku_code: SKU code
            page: Page number for pagination
            page_size: Number of products per page
            
        Returns:
            Dictionary containing filtered products and metadata
        """
        endpoint = f"{self.BASE_URL}/filter-products"
        
        # Build request body with only provided filters
        body = {}
        if search:
            body["search"] = search
        if product_code:
            body["product_code"] = product_code
        if colors:
            body["colors"] = colors
        if sizes:
            body["sizes"] = sizes
        if material:
            body["material"] = material
        if sku_code:
            body["sku_code"] = sku_code
        if page:
            body["page"] = page
        if page_size:
            body["page_size"] = page_size
        
        try:
            response = self.session.post(endpoint, json=body, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            logger.info(f"Fetched {len(data.get('data', {}).get('products', []))} products")
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            return {
                "status": 500,
                "message": f"Failed to fetch products: {str(e)}",
                "data": {"products": [], "total": 0}
            }
    
    def search_products(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """
        Search products by text query
        
        Args:
            query: Search term
            limit: Maximum number of results
            
        Returns:
            List of product dictionaries
        """
        result = self.filter_products(search=query, page_size=limit)
        return result.get("data", {}).get("products", [])
    
    def get_product_by_code(self, product_code: str) -> Optional[Dict[str, Any]]:
        """
        Get specific product by code
        
        Args:
            product_code: Product code
            
        Returns:
            Product dictionary or None if not found
        """
        result = self.filter_products(product_code=product_code)
        products = result.get("data", {}).get("products", [])
        return products[0] if products else None
    
    def get_products_by_category(self, category: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get products by category (using search)
        
        Args:
            category: Category name (e.g., "Men's Fashion", "Kids' Fashion")
            limit: Maximum number of results
            
        Returns:
            List of product dictionaries
        """
        result = self.filter_products(search=category, page_size=limit)
        return result.get("data", {}).get("products", [])
    
    def get_products_by_material(self, material: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get products by material type
        
        Args:
            material: Material type (e.g., "cotton", "polyester")
            limit: Maximum number of results
            
        Returns:
            List of product dictionaries
        """
        result = self.filter_products(material=material, page_size=limit)
        return result.get("data", {}).get("products", [])
    
    def get_products_by_color(self, colors: List[str], limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get products by color
        
        Args:
            colors: List of color names
            limit: Maximum number of results
            
        Returns:
            List of product dictionaries
        """
        result = self.filter_products(colors=colors, page_size=limit)
        return result.get("data", {}).get("products", [])
    
    def format_product_for_chat(self, product: Dict[str, Any], language: str = "ar") -> str:
        """
        Format product details for chat display
        
        Args:
            product: Product dictionary from API
            language: Display language ('ar' or 'en')
            
        Returns:
            Formatted product string
        """
        if language == "ar":
            text = f"🛍️ **{product['name']}**\n"
            text += f"💰 السعر: {product['final_price']} جنيه"
            
            if product.get('has_discount'):
                text += f" (خصم {product['discount']}%)"
            
            text += f"\n⭐ التقييم: {product.get('rating', 0)} ({product.get('count_rating', 0)} تقييم)"
            text += f"\n📦 المتاح: {product.get('stock_quantity', 0)} قطعة"
            text += f"\n🏪 البائع: {product.get('store_name', 'غير محدد')}"
            
            if product.get('is_best_seller'):
                text += "\n🔥 الأكثر مبيعاً"
            if product.get('is_new_arrival'):
                text += "\n✨ وصل حديثاً"
            if product.get('is_free_delivery'):
                text += "\n🚚 توصيل مجاني"
            
            text += f"\n🔗 [عرض المنتج](https://bww-store.com/product/{product['slug']})"
            
        else:
            text = f"🛍️ **{product['name']}**\n"
            text += f"💰 Price: {product['final_price']} EGP"
            
            if product.get('has_discount'):
                text += f" ({product['discount']}% off)"
            
            text += f"\n⭐ Rating: {product.get('rating', 0)} ({product.get('count_rating', 0)} reviews)"
            text += f"\n📦 Stock: {product.get('stock_quantity', 0)} units"
            text += f"\n🏪 Seller: {product.get('store_name', 'N/A')}"
            
            if product.get('is_best_seller'):
                text += "\n🔥 Best Seller"
            if product.get('is_new_arrival'):
                text += "\n✨ New Arrival"
            if product.get('is_free_delivery'):
                text += "\n🚚 Free Delivery"
            
            text += f"\n🔗 [View Product](https://bww-store.com/product/{product['slug']})"
        
        return text


# Create global instance
bww_client = BWWAPIClient(language="ar")
