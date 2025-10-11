"""
Product API integration module
"""
import requests

class ProductAPI:
    def __init__(self, api_url, api_key=None):
        self.api_url = api_url
        self.api_key = api_key

    def get_products(self):
        headers = {'Authorization': f'Bearer {self.api_key}'} if self.api_key else {}
        response = requests.get(f'{self.api_url}/products', headers=headers)
        return response.json() if response.status_code == 200 else []

    def get_product(self, product_id):
        headers = {'Authorization': f'Bearer {self.api_key}'} if self.api_key else {}
        response = requests.get(f'{self.api_url}/products/{product_id}', headers=headers)
        return response.json() if response.status_code == 200 else None

# Example usage:
# api = ProductAPI('https://api.company.com', 'your_api_key')
# products = api.get_products()
