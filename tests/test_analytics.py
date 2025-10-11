import unittest
from analytics import Analytics

class TestAnalytics(unittest.TestCase):
    def test_user_query_stats(self):
        analytics = Analytics()
        stats = analytics.get_user_query_stats()
        self.assertIsInstance(stats, dict)

    def test_sales_stats(self):
        analytics = Analytics()
        stats = analytics.get_sales_stats()
        self.assertIn('total_sales', stats)
        self.assertIn('conversion_rate', stats)

if __name__ == '__main__':
    unittest.main()
