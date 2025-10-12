"""
Product Sync Script for BWW Store
Fetches real products from BWW API and syncs with local products.json
"""
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, List
from bww_api_client import BWWAPIClient

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ProductSyncManager:
    """Manage product synchronization between BWW API and local database"""
    
    def __init__(self, products_file: str = "data/products.json"):
        """
        Initialize sync manager
        
        Args:
            products_file: Path to local products.json file
        """
        self.products_file = Path(products_file)
        self.api_client = BWWAPIClient()
        
        # Ensure data directory exists
        self.products_file.parent.mkdir(parents=True, exist_ok=True)
    
    def fetch_all_products(self, max_pages: int = 15) -> List[Dict]:
        """
        Fetch all products from BWW API with pagination
        
        Args:
            max_pages: Maximum number of pages to fetch
            
        Returns:
            List of all products
        """
        all_products = []
        page = 1
        
        logger.info("🔄 Starting to fetch products from BWW API...")
        
        while page <= max_pages:
            logger.info(f"📄 Fetching page {page}...")
            
            # Fetch products for this page
            response = self.api_client.filter_products(page=page, page_size=10)
            
            # Check if response has products
            data = response.get('data', {})
            products = data.get('products', [])
            
            if not products:
                logger.info(f"✅ No more products found. Stopped at page {page}")
                break
            
            all_products.extend(products)
            logger.info(f"✅ Fetched {len(products)} products from page {page} (Total so far: {len(all_products)})")
            
            # Check if there are more pages
            pagination = data.get('pagination', {})
            last_page = pagination.get('last_page', page)
            total_pages = pagination.get('total_pages', page)
            
            if page >= max(last_page, total_pages):
                logger.info(f"✅ Reached last page ({page})")
                break
            
            page += 1
        
        logger.info(f"🎉 Total products fetched: {len(all_products)}")
        return all_products
    
    def transform_product(self, api_product: Dict) -> Dict:
        """
        Transform API product format to local format
        
        Args:
            api_product: Product data from BWW API
            
        Returns:
            Transformed product in local format
        """
        # Extract product details
        product_id = api_product.get('id', '')
        name = api_product.get('name', 'Unknown Product')
        
        # Use final_price (after discount) if available, otherwise original_price
        price = float(api_product.get('final_price', api_product.get('original_price', 0)))
        original_price = float(api_product.get('original_price', 0))
        
        # Extract category
        category_data = api_product.get('category', {})
        category_name = category_data.get('name', 'General')
        category_en = category_data.get('name_en', 'General')
        
        # Stock quantity from API
        total_stock = int(api_product.get('stock_quantity', 0))
        
        # Get image URL
        image_url = api_product.get('main_image', '')
        
        # Extract tags/features
        tags = []
        
        # Add store name
        if api_product.get('store_name'):
            tags.append(api_product['store_name'])
        
        # Add sold by
        if api_product.get('sold_by'):
            tags.append(api_product['sold_by'])
        
        # Add discount info if has discount
        if api_product.get('has_discount'):
            discount = api_product.get('discount', 0)
            tags.append(f'{discount}% خصم')
        
        # Add best seller badge
        if api_product.get('is_best_seller'):
            tags.append('Best Seller')
        
        # Add new arrival badge
        if api_product.get('is_new_arrival'):
            tags.append('New Arrival')
        
        # Add free delivery badge
        if api_product.get('is_free_delivery'):
            tags.append('Free Delivery')
        
        # Add rating
        rating = api_product.get('rating', 0)
        if rating:
            tags.append(f'⭐ {rating}')
        
        # For sizes, we'll need to fetch product details or use common sizes
        # For now, use standard sizes as placeholder
        sizes_available = ["S", "M", "L", "XL"]
        
        # Transform to local format
        return {
            "product_id": str(product_id),
            "name": name,
            "price": price,
            "original_price": original_price,
            "sizes_available": sizes_available,
            "stock_quantity": total_stock,
            "image_url": image_url,
            "category": category_name,
            "category_en": category_en,
            "tags": tags,
            "rating": rating,
            "sold_count": api_product.get('sold_count', 0),
            "is_refundable": api_product.get('is_refundable', False),
            "has_discount": api_product.get('has_discount', False),
            "discount_percentage": api_product.get('discount', 0),
            "last_updated": datetime.now().isoformat(),
            "api_source": "bww_api",
            "slug": api_product.get('slug', '')
        }
    
    def sync_products(self, save_backup: bool = True) -> Dict:
        """
        Sync products from BWW API to local database
        
        Args:
            save_backup: Whether to create backup of existing products.json
            
        Returns:
            Sync statistics
        """
        stats = {
            'fetched': 0,
            'transformed': 0,
            'saved': 0,
            'errors': 0,
            'timestamp': datetime.now().isoformat()
        }
        
        try:
            # Backup existing file if it exists
            if save_backup and self.products_file.exists():
                backup_file = self.products_file.with_suffix('.json.backup')
                backup_file.write_text(self.products_file.read_text())
                logger.info(f"💾 Backup saved to {backup_file}")
            
            # Fetch all products from API
            api_products = self.fetch_all_products()
            stats['fetched'] = len(api_products)
            
            if not api_products:
                logger.warning("⚠️ No products fetched from API")
                return stats
            
            # Transform products to local format
            local_products = []
            for api_product in api_products:
                try:
                    transformed = self.transform_product(api_product)
                    local_products.append(transformed)
                    stats['transformed'] += 1
                except Exception as e:
                    logger.error(f"❌ Error transforming product {api_product.get('id')}: {e}")
                    stats['errors'] += 1
            
            # Save to file
            self.products_file.write_text(
                json.dumps(local_products, ensure_ascii=False, indent=2),
                encoding='utf-8'
            )
            stats['saved'] = len(local_products)
            
            logger.info(f"✅ Products saved to {self.products_file}")
            logger.info(f"📊 Sync Statistics:")
            logger.info(f"   - Fetched: {stats['fetched']}")
            logger.info(f"   - Transformed: {stats['transformed']}")
            logger.info(f"   - Saved: {stats['saved']}")
            logger.info(f"   - Errors: {stats['errors']}")
            
            return stats
            
        except Exception as e:
            logger.error(f"❌ Sync failed: {str(e)}")
            stats['errors'] += 1
            return stats
    
    def get_product_by_id(self, product_id: str) -> Dict:
        """
        Get a specific product by ID from local database
        
        Args:
            product_id: Product ID
            
        Returns:
            Product data or None
        """
        if not self.products_file.exists():
            return None
        
        try:
            products = json.loads(self.products_file.read_text(encoding='utf-8'))
            for product in products:
                if str(product.get('product_id')) == str(product_id):
                    return product
            return None
        except Exception as e:
            logger.error(f"❌ Error reading product: {e}")
            return None
    
    def search_products(self, query: str, category: str = None, 
                       max_results: int = 10) -> List[Dict]:
        """
        Search products in local database
        
        Args:
            query: Search query
            category: Filter by category
            max_results: Maximum results to return
            
        Returns:
            List of matching products
        """
        if not self.products_file.exists():
            return []
        
        try:
            products = json.loads(self.products_file.read_text(encoding='utf-8'))
            results = []
            query_lower = query.lower()
            
            for product in products:
                # Filter by category if provided
                if category and product.get('category') != category:
                    continue
                
                # Search in name and tags
                if (query_lower in product.get('name', '').lower() or
                    any(query_lower in tag.lower() for tag in product.get('tags', []))):
                    results.append(product)
                
                if len(results) >= max_results:
                    break
            
            return results
        except Exception as e:
            logger.error(f"❌ Error searching products: {e}")
            return []


def main():
    """Main sync function"""
    print("🚀 BWW Store Product Sync Tool")
    print("=" * 50)
    
    sync_manager = ProductSyncManager()
    
    # Run sync
    print("\n🔄 Starting product synchronization...")
    stats = sync_manager.sync_products()
    
    print("\n" + "=" * 50)
    print("✅ Sync completed!")
    print(f"📊 Statistics:")
    print(f"   - Products fetched from API: {stats['fetched']}")
    print(f"   - Products transformed: {stats['transformed']}")
    print(f"   - Products saved: {stats['saved']}")
    print(f"   - Errors: {stats['errors']}")
    print(f"   - Timestamp: {stats['timestamp']}")
    
    # Show sample products
    if stats['saved'] > 0:
        print("\n📦 Sample Products:")
        sample_products = sync_manager.search_products("", max_results=5)
        for i, product in enumerate(sample_products, 1):
            print(f"\n{i}. {product['name']}")
            print(f"   - Price: {product['price']} EGP")
            print(f"   - Category: {product['category']}")
            print(f"   - Stock: {product['stock_quantity']}")
            print(f"   - Sizes: {', '.join(product['sizes_available'])}")


if __name__ == "__main__":
    main()
