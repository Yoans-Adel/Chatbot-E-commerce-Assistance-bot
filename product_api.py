"""
Product API integration module
Supports both GET and POST methods for product retrieval and filtering
"""
import requests
from typing import Optional, List, Dict, Any

class ProductAPI:
    def __init__(self, api_url, api_key=None, api_password=None):
        """
        Initialize Product API client
        
        Args:
            api_url: Base URL of the API
            api_key: API key for Bearer token authentication (optional)
            api_password: API password for X-API-PASSWORD header authentication (optional)
        """
        self.api_url = api_url
        self.api_key = api_key
        self.api_password = api_password

    def _get_headers(self, include_password=False):
        """
        Build headers for API requests
        
        Args:
            include_password: Whether to include X-API-PASSWORD header
            
        Returns:
            Dictionary of headers
        """
        headers = {
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'Accept-Language': 'ar'
        }
        
        if self.api_key:
            headers['Authorization'] = f'Bearer {self.api_key}'
        
        if include_password and self.api_password:
            headers['X-API-PASSWORD'] = self.api_password
        
        return headers

    def get_products(self):
        """
        Get all products using GET method
        
        Returns:
            List of products or empty list on failure
        """
        headers = self._get_headers()
        try:
            response = requests.get(f'{self.api_url}/products', headers=headers)
            return response.json() if response.status_code == 200 else []
        except Exception:
            return []

    def get_product(self, product_id):
        """
        Get a specific product by ID
        
        Args:
            product_id: Product identifier
            
        Returns:
            Product details or None on failure
        """
        headers = self._get_headers()
        try:
            response = requests.get(f'{self.api_url}/products/{product_id}', headers=headers)
            return response.json() if response.status_code == 200 else None
        except Exception:
            return None

    def filter_products(self, 
                       colors: Optional[List[str]] = None,
                       search: Optional[str] = None,
                       product_code: Optional[str] = None,
                       sizes: Optional[List[str]] = None,
                       material: Optional[str] = None,
                       sku_code: Optional[str] = None) -> Dict[str, Any]:
        """
        Filter products using POST method with advanced filtering options
        
        This method supports filtering by multiple criteria:
        - colors: List of color names to filter by
        - search: Search query string
        - product_code: Specific product code
        - sizes: List of sizes (e.g., ['S', 'M', 'L', 'XL'])
        - material: Material type filter
        - sku_code: SKU code filter
        
        Args:
            colors: List of color names
            search: Search query
            product_code: Product code
            sizes: List of sizes
            material: Material type
            sku_code: SKU code
            
        Returns:
            Dictionary containing filtered products and metadata
            
        Example:
            api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='your_password')
            result = api.filter_products(colors=['أحمر', 'أزرق'], sizes=['M', 'L'])
        """
        headers = self._get_headers(include_password=True)
        
        # Build request body with provided filters
        body = {}
        
        if colors:
            body['colors'] = colors
        if search:
            body['search'] = search
        if product_code:
            body['product_code'] = product_code
        if sizes:
            body['sizes'] = sizes
        if material:
            body['material'] = material
        if sku_code:
            body['sku_code'] = sku_code
        
        try:
            response = requests.post(
                f'{self.api_url}/filter-products',
                headers=headers,
                json=body
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {
                    'success': False,
                    'error': f'Request failed with status {response.status_code}',
                    'products': []
                }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'products': []
            }

# Example usage:
# Basic GET requests:
# api = ProductAPI('https://api.company.com', api_key='your_api_key')
# products = api.get_products()
# product = api.get_product('TS001')

# Advanced POST filtering (e.g., for external APIs like bww-store.com):
# api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='your_api_password')
# result = api.filter_products(colors=['أحمر', 'أزرق'], sizes=['M', 'L'])
# products = result.get('products', [])
