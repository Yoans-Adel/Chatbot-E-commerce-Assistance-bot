"""Database handler for product management backed by the local JSON data."""
from __future__ import annotations

import json
from pathlib import Path
from typing import List, Dict, Optional, Any

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_PRODUCTS_PATH = BASE_DIR / "data" / "products.json"


class ProductDatabase:
    """Handler for product database operations."""

    def __init__(self, db_path: Optional[str] = None):
        """Initialize the product database."""
        self.db_path = Path(db_path) if db_path else DEFAULT_PRODUCTS_PATH
        self.products = self._load_products()
    
    def _load_products(self) -> List[Dict[str, Any]]:
        """Load products from JSON file"""
        try:
            with self.db_path.open('r', encoding='utf-8') as file_handle:
                return json.load(file_handle)
        except FileNotFoundError:
            print(f"Warning: {self.db_path} not found. Using empty product list.")
            return []
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {self.db_path}")
            return []
    
    def get_all_products(self) -> List[Dict[str, Any]]:
        """Get all products"""
        return self.products
    
    def get_product_by_id(self, product_id: str) -> Optional[Dict[str, Any]]:
        """
        Get a specific product by ID
        
        Args:
            product_id: Product ID to search for
            
        Returns:
            Product dictionary or None if not found
        """
        for product in self.products:
            if product.get('product_id') == product_id:
                return product
        return None
    
    def search_products(self, query: str) -> List[Dict[str, Any]]:
        """
        Search products by name or tags
        
        Args:
            query: Search query string
            
        Returns:
            List of matching products
        """
        query = query.lower()
        results = []
        
        for product in self.products:
            # Search in name
            if query in product.get('name', '').lower():
                results.append(product)
                continue
            
            # Search in tags
            tags = product.get('tags', [])
            if any(query in tag.lower() for tag in tags):
                results.append(product)
                continue
            
            # Search in category
            if query in product.get('category', '').lower():
                results.append(product)
        
        return results
    
    def filter_by_price_range(self, min_price: float = 0, 
                             max_price: float = float('inf')) -> List[Dict[str, Any]]:
        """
        Filter products by price range
        
        Args:
            min_price: Minimum price
            max_price: Maximum price
            
        Returns:
            List of products in price range
        """
        return [
            product for product in self.products
            if min_price <= product.get('price', 0) <= max_price
        ]
    
    def filter_by_category(self, category: str) -> List[Dict[str, Any]]:
        """
        Filter products by category
        
        Args:
            category: Category name
            
        Returns:
            List of products in category
        """
        return [
            product for product in self.products
            if product.get('category', '').lower() == category.lower()
        ]
    
    def check_availability(self, product_id: str, size: str = None) -> Dict[str, Any]:
        """
        Check product availability
        
        Args:
            product_id: Product ID
            size: Optional size to check
            
        Returns:
            Availability information
        """
        product = self.get_product_by_id(product_id)
        
        if not product:
            return {
                'available': False,
                'message': 'المنتج غير موجود',
                'product_id': product_id
            }
        
        stock = product.get('stock_quantity', {})
        
        if size:
            quantity = stock.get(size, 0)
            return {
                'available': quantity > 0,
                'quantity': quantity,
                'size': size,
                'product_name': product.get('name'),
                'message': f'متوفر {quantity} قطعة' if quantity > 0 else 'غير متوفر في هذا المقاس'
            }
        
        # Check overall availability
        total_stock = sum(stock.values()) if isinstance(stock, dict) else 0
        available_sizes = [s for s, q in stock.items() if q > 0] if isinstance(stock, dict) else []
        
        return {
            'available': total_stock > 0,
            'total_quantity': total_stock,
            'available_sizes': available_sizes,
            'product_name': product.get('name'),
            'message': f'متوفر بالمقاسات: {", ".join(available_sizes)}' if available_sizes else 'غير متوفر'
        }
    
    def compare_products(self, product_ids: List[str]) -> List[Dict[str, Any]]:
        """
        Compare multiple products
        
        Args:
            product_ids: List of product IDs to compare
            
        Returns:
            List of products with comparison info
        """
        products = []
        for pid in product_ids:
            product = self.get_product_by_id(pid)
            if product:
                products.append(product)
        
        return sorted(products, key=lambda x: x.get('price', 0))
    
    def get_product_details(self, product_id: str) -> str:
        """
        Get formatted product details
        
        Args:
            product_id: Product ID
            
        Returns:
            Formatted string with product details
        """
        product = self.get_product_by_id(product_id)
        
        if not product:
            return "المنتج غير موجود"
        
        details = f"📦 {product.get('name', 'N/A')}\n"
        details += f"💰 السعر: {product.get('price', 0)} جنيه\n"
        
        sizes = product.get('sizes_available', [])
        if sizes:
            details += f"📏 المقاسات المتاحة: {', '.join(sizes)}\n"
        
        stock = product.get('stock_quantity', {})
        if isinstance(stock, dict):
            available_sizes = [f"{s} ({q} قطعة)" for s, q in stock.items() if q > 0]
            if available_sizes:
                details += f"✅ المخزون: {', '.join(available_sizes)}\n"
            else:
                details += "❌ غير متوفر حالياً\n"
        
        if product.get('image_url'):
            details += f"🖼️ الصورة: {product.get('image_url')}\n"
        
        return details
