"""
Analytics module for user queries, sales, and conversion rates
"""
import json
from datetime import datetime
from collections import defaultdict
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_LOG_PATH = BASE_DIR / "logs" / "chatbot.log"
DEFAULT_SALES_PATH = BASE_DIR / "data" / "sales.json"

class Analytics:
    def __init__(self, log_file: str = None):
        self.log_file = Path(log_file) if log_file else DEFAULT_LOG_PATH

    def get_user_query_stats(self):
        stats = defaultdict(int)
        if not self.log_file.exists():
            return dict(stats)

        with self.log_file.open('r', encoding='utf-8') as log_handle:
            for line in log_handle:
                if 'User Query:' in line:
                    stats['total_queries'] += 1
        return dict(stats)

    def get_sales_stats(self, sales_file: str = None):
        sales_path = Path(sales_file) if sales_file else DEFAULT_SALES_PATH
        try:
            with sales_path.open('r', encoding='utf-8') as sales_handle:
                sales = json.load(sales_handle)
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
