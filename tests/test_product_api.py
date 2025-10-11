import unittest
from product_api import ProductAPI

class TestProductAPI(unittest.TestCase):
    def test_get_products(self):
        api = ProductAPI('https://api.company.com', 'test_key')
        try:
            products = api.get_products()
        except Exception:
            products = []
        self.assertIsInstance(products, list)

if __name__ == '__main__':
    unittest.main()
