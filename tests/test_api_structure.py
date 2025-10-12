"""
Test script to check BWW API response structure
"""
import json
from bww_api_client import BWWAPIClient

# Create client
client = BWWAPIClient()

# Fetch one page
response = client.filter_products(page=1, page_size=2)

# Print full response
print("=" * 80)
print("FULL API RESPONSE:")
print("=" * 80)
print(json.dumps(response, indent=2, ensure_ascii=False))

# Print first product details
products = response.get('data', {}).get('products', [])
if products:
    print("\n" + "=" * 80)
    print("FIRST PRODUCT DETAILS:")
    print("=" * 80)
    print(json.dumps(products[0], indent=2, ensure_ascii=False))
