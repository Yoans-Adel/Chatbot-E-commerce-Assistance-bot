import unittest
from unittest.mock import Mock, patch
from product_api import ProductAPI

class TestProductAPI(unittest.TestCase):
    def test_init_with_api_key(self):
        """Test initialization with API key"""
        api = ProductAPI('https://api.company.com', api_key='test_key')
        self.assertEqual(api.api_url, 'https://api.company.com')
        self.assertEqual(api.api_key, 'test_key')
        self.assertIsNone(api.api_password)
    
    def test_init_with_api_password(self):
        """Test initialization with API password"""
        api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='test_password')
        self.assertEqual(api.api_url, 'https://api-v1.bww-store.com/api/v1')
        self.assertIsNone(api.api_key)
        self.assertEqual(api.api_password, 'test_password')
    
    def test_get_headers_with_api_key(self):
        """Test header generation with API key"""
        api = ProductAPI('https://api.company.com', api_key='test_key')
        headers = api._get_headers()
        self.assertIn('Authorization', headers)
        self.assertEqual(headers['Authorization'], 'Bearer test_key')
        self.assertNotIn('X-API-PASSWORD', headers)
    
    def test_get_headers_with_api_password(self):
        """Test header generation with API password"""
        api = ProductAPI('https://api.company.com', api_password='test_password')
        headers = api._get_headers(include_password=True)
        self.assertIn('X-API-PASSWORD', headers)
        self.assertEqual(headers['X-API-PASSWORD'], 'test_password')
        self.assertEqual(headers['Accept'], 'application/json')
        self.assertEqual(headers['Content-Type'], 'application/json')
    
    @patch('product_api.requests.get')
    def test_get_products_success(self, mock_get):
        """Test successful get_products call"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = [{'id': '1', 'name': 'Test Product'}]
        mock_get.return_value = mock_response
        
        api = ProductAPI('https://api.company.com', api_key='test_key')
        products = api.get_products()
        
        self.assertIsInstance(products, list)
        self.assertEqual(len(products), 1)
        self.assertEqual(products[0]['name'], 'Test Product')
    
    @patch('product_api.requests.get')
    def test_get_products_failure(self, mock_get):
        """Test get_products with failed response"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        api = ProductAPI('https://api.company.com', api_key='test_key')
        products = api.get_products()
        
        self.assertIsInstance(products, list)
        self.assertEqual(len(products), 0)
    
    @patch('product_api.requests.get')
    def test_get_product_success(self, mock_get):
        """Test successful get_product call"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'id': 'TS001', 'name': 'Test Product'}
        mock_get.return_value = mock_response
        
        api = ProductAPI('https://api.company.com', api_key='test_key')
        product = api.get_product('TS001')
        
        self.assertIsNotNone(product)
        self.assertEqual(product['id'], 'TS001')
    
    @patch('product_api.requests.get')
    def test_get_product_not_found(self, mock_get):
        """Test get_product with 404 response"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        api = ProductAPI('https://api.company.com', api_key='test_key')
        product = api.get_product('INVALID')
        
        self.assertIsNone(product)
    
    @patch('product_api.requests.post')
    def test_filter_products_with_colors(self, mock_post):
        """Test filter_products with color filter"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'success': True,
            'products': [
                {'id': '1', 'name': 'Red Shirt', 'color': 'أحمر'},
                {'id': '2', 'name': 'Blue Shirt', 'color': 'أزرق'}
            ]
        }
        mock_post.return_value = mock_response
        
        api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='test_password')
        result = api.filter_products(colors=['أحمر', 'أزرق'])
        
        self.assertTrue(result['success'])
        self.assertEqual(len(result['products']), 2)
        
        # Verify the request was made with correct parameters
        mock_post.assert_called_once()
        call_kwargs = mock_post.call_args[1]
        self.assertIn('colors', call_kwargs['json'])
        self.assertEqual(call_kwargs['json']['colors'], ['أحمر', 'أزرق'])
    
    @patch('product_api.requests.post')
    def test_filter_products_with_multiple_filters(self, mock_post):
        """Test filter_products with multiple filters"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'success': True,
            'products': [{'id': '1', 'name': 'Red M Shirt'}]
        }
        mock_post.return_value = mock_response
        
        api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='test_password')
        result = api.filter_products(
            colors=['أحمر'],
            sizes=['M', 'L'],
            search='قميص'
        )
        
        self.assertTrue(result['success'])
        
        # Verify all filters were included in the request
        call_kwargs = mock_post.call_args[1]
        self.assertIn('colors', call_kwargs['json'])
        self.assertIn('sizes', call_kwargs['json'])
        self.assertIn('search', call_kwargs['json'])
    
    @patch('product_api.requests.post')
    def test_filter_products_with_api_password_header(self, mock_post):
        """Test that filter_products includes X-API-PASSWORD header"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'success': True, 'products': []}
        mock_post.return_value = mock_response
        
        api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='secret123')
        api.filter_products(colors=['أحمر'])
        
        # Verify the headers included the password
        call_kwargs = mock_post.call_args[1]
        self.assertIn('X-API-PASSWORD', call_kwargs['headers'])
        self.assertEqual(call_kwargs['headers']['X-API-PASSWORD'], 'secret123')
    
    @patch('product_api.requests.post')
    def test_filter_products_request_failure(self, mock_post):
        """Test filter_products with failed request"""
        mock_response = Mock()
        mock_response.status_code = 500
        mock_post.return_value = mock_response
        
        api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='test_password')
        result = api.filter_products(colors=['أحمر'])
        
        self.assertFalse(result['success'])
        self.assertIn('error', result)
        self.assertEqual(result['products'], [])
    
    @patch('product_api.requests.post')
    def test_filter_products_exception_handling(self, mock_post):
        """Test filter_products with exception"""
        mock_post.side_effect = Exception('Connection error')
        
        api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='test_password')
        result = api.filter_products(colors=['أحمر'])
        
        self.assertFalse(result['success'])
        self.assertIn('error', result)
        self.assertEqual(result['products'], [])
    
    def test_filter_products_all_parameters(self):
        """Test filter_products body construction with all parameters"""
        api = ProductAPI('https://api-v1.bww-store.com/api/v1', api_password='test_password')
        
        with patch('product_api.requests.post') as mock_post:
            mock_response = Mock()
            mock_response.status_code = 200
            mock_response.json.return_value = {'success': True, 'products': []}
            mock_post.return_value = mock_response
            
            api.filter_products(
                colors=['أحمر', 'أزرق'],
                search='قميص',
                product_code='PC001',
                sizes=['M', 'L', 'XL'],
                material='قطن',
                sku_code='SKU123'
            )
            
            # Verify all parameters were included
            call_kwargs = mock_post.call_args[1]
            body = call_kwargs['json']
            self.assertEqual(body['colors'], ['أحمر', 'أزرق'])
            self.assertEqual(body['search'], 'قميص')
            self.assertEqual(body['product_code'], 'PC001')
            self.assertEqual(body['sizes'], ['M', 'L', 'XL'])
            self.assertEqual(body['material'], 'قطن')
            self.assertEqual(body['sku_code'], 'SKU123')

if __name__ == '__main__':
    unittest.main()
