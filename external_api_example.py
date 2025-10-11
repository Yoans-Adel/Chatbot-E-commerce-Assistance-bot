"""
Example usage of ProductAPI with external API integration
Demonstrates how to use the filter_products method with various filtering options
"""
from product_api import ProductAPI

def example_basic_get_requests():
    """Example: Basic GET requests with Bearer token authentication"""
    print("=" * 60)
    print("Example 1: Basic GET requests")
    print("=" * 60)
    
    # Initialize with API key for Bearer token authentication
    api = ProductAPI('https://api.company.com', api_key='your_api_key')
    
    # Get all products
    products = api.get_products()
    print(f"Retrieved {len(products)} products")
    
    # Get specific product
    product = api.get_product('TS001')
    if product:
        print(f"Product: {product.get('name', 'N/A')}")
    print()


def example_filter_by_colors():
    """Example: Filter products by colors"""
    print("=" * 60)
    print("Example 2: Filter by colors")
    print("=" * 60)
    
    # Initialize with API password for X-API-PASSWORD header authentication
    api = ProductAPI(
        'https://api-v1.bww-store.com/api/v1',
        api_password='your_api_password'
    )
    
    # Filter by colors
    result = api.filter_products(colors=['أحمر', 'أزرق', 'أخضر'])
    
    if result.get('success'):
        products = result.get('products', [])
        print(f"Found {len(products)} products in red, blue, or green")
        for product in products[:3]:  # Show first 3
            print(f"  - {product.get('name')} ({product.get('color')})")
    else:
        print(f"Error: {result.get('error')}")
    print()


def example_filter_by_size_and_color():
    """Example: Filter by both size and color"""
    print("=" * 60)
    print("Example 3: Filter by size and color")
    print("=" * 60)
    
    api = ProductAPI(
        'https://api-v1.bww-store.com/api/v1',
        api_password='your_api_password'
    )
    
    # Filter by colors and sizes
    result = api.filter_products(
        colors=['أحمر'],
        sizes=['M', 'L', 'XL']
    )
    
    if result.get('success'):
        products = result.get('products', [])
        print(f"Found {len(products)} red products in M, L, or XL sizes")
    else:
        print(f"Error: {result.get('error')}")
    print()


def example_advanced_filtering():
    """Example: Advanced filtering with multiple criteria"""
    print("=" * 60)
    print("Example 4: Advanced filtering")
    print("=" * 60)
    
    api = ProductAPI(
        'https://api-v1.bww-store.com/api/v1',
        api_password='your_api_password'
    )
    
    # Filter with multiple criteria
    result = api.filter_products(
        colors=['أحمر', 'أزرق'],
        sizes=['M', 'L'],
        material='قطن',
        search='قميص'
    )
    
    if result.get('success'):
        products = result.get('products', [])
        print(f"Found {len(products)} cotton shirts in red/blue, size M/L")
        
        for product in products[:3]:  # Show first 3
            print(f"\n  Product: {product.get('name')}")
            print(f"  Price: {product.get('price')} EGP")
            print(f"  Color: {product.get('color')}")
            print(f"  Material: {product.get('material')}")
            print(f"  Available sizes: {', '.join(product.get('sizes_available', []))}")
    else:
        print(f"Error: {result.get('error')}")
    print()


def example_search_only():
    """Example: Search products by query"""
    print("=" * 60)
    print("Example 5: Search products")
    print("=" * 60)
    
    api = ProductAPI(
        'https://api-v1.bww-store.com/api/v1',
        api_password='your_api_password'
    )
    
    # Search for products
    result = api.filter_products(search='تيشيرت قطن')
    
    if result.get('success'):
        products = result.get('products', [])
        print(f"Search results: {len(products)} products found")
    else:
        print(f"Error: {result.get('error')}")
    print()


def example_filter_by_product_code():
    """Example: Filter by product code"""
    print("=" * 60)
    print("Example 6: Filter by product code")
    print("=" * 60)
    
    api = ProductAPI(
        'https://api-v1.bww-store.com/api/v1',
        api_password='your_api_password'
    )
    
    # Filter by product code
    result = api.filter_products(product_code='PC001')
    
    if result.get('success'):
        products = result.get('products', [])
        if products:
            product = products[0]
            print(f"Product found: {product.get('name')}")
            print(f"Product code: {product.get('product_code')}")
    else:
        print(f"Error: {result.get('error')}")
    print()


def example_filter_by_sku():
    """Example: Filter by SKU code"""
    print("=" * 60)
    print("Example 7: Filter by SKU code")
    print("=" * 60)
    
    api = ProductAPI(
        'https://api-v1.bww-store.com/api/v1',
        api_password='your_api_password'
    )
    
    # Filter by SKU code
    result = api.filter_products(sku_code='SKU-TS001-M-RED')
    
    if result.get('success'):
        products = result.get('products', [])
        if products:
            product = products[0]
            print(f"Product found: {product.get('name')}")
            print(f"SKU: {product.get('sku_code')}")
    else:
        print(f"Error: {result.get('error')}")
    print()


def example_all_filters():
    """Example: Using all available filters"""
    print("=" * 60)
    print("Example 8: All filters combined")
    print("=" * 60)
    
    api = ProductAPI(
        'https://api-v1.bww-store.com/api/v1',
        api_password='your_api_password'
    )
    
    # Use all available filters
    result = api.filter_products(
        colors=['أحمر', 'أزرق'],
        sizes=['M', 'L', 'XL'],
        material='قطن',
        search='قميص رجالي',
        product_code='PC',  # Partial match
        sku_code='SKU'  # Partial match
    )
    
    if result.get('success'):
        products = result.get('products', [])
        print(f"Highly filtered results: {len(products)} products")
    else:
        print(f"Error: {result.get('error')}")
    print()


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("ProductAPI External Integration Examples")
    print("=" * 60)
    print("\nNote: These examples demonstrate the API usage.")
    print("Replace 'your_api_password' with actual credentials to run.\n")
    
    # Run examples
    # Uncomment the examples you want to run:
    
    # example_basic_get_requests()
    # example_filter_by_colors()
    # example_filter_by_size_and_color()
    # example_advanced_filtering()
    # example_search_only()
    # example_filter_by_product_code()
    # example_filter_by_sku()
    # example_all_filters()
    
    print("\n" + "=" * 60)
    print("Examples completed")
    print("=" * 60)
