"""
Analytics module for user queries, sales, and conversion rates
"""
import json
from datetime import datetime
from collections import defaultdict

class Analytics:
    def __init__(self, log_file='chatbot.log'):
        self.log_file = log_file

    def get_user_query_stats(self):
        stats = defaultdict(int)
        with open(self.log_file, 'r', encoding='utf-8') as f:
            for line in f:
                if 'User Query:' in line:
                    stats['total_queries'] += 1
        return dict(stats)

    def get_sales_stats(self, sales_file='sales.json'):
        try:
            with open(sales_file, 'r', encoding='utf-8') as f:
                sales = json.load(f)
        except Exception:
            sales = []
        total_sales = sum(order['total'] for order in sales)
        conversion_rate = len(sales) / max(1, self.get_user_query_stats().get('total_queries', 1))
        return {
            'total_sales': total_sales,
            'orders': len(sales),
            'conversion_rate': conversion_rate
        }

# Example usage:
# analytics = Analytics()
# print(analytics.get_user_query_stats())
# print(analytics.get_sales_stats())
