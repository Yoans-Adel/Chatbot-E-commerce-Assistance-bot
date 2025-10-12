"""
Product Recommendation Engine
Provides personalized product recommendations based on customer behavior
"""
from typing import Dict, List, Optional
from datetime import datetime
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_INTERACTIONS_PATH = BASE_DIR / "data" / "interactions.json"


class RecommendationEngine:
    """Generates product recommendations"""
    
    def __init__(self, db_handler, interaction_history_path: Optional[str] = None):
        """
        Initialize recommendation engine
        
        Args:
            db_handler: ProductDatabase instance
            interaction_history_path: Path to store interaction history
        """
        self.db = db_handler
        self.history_path = (
            Path(interaction_history_path)
            if interaction_history_path
            else DEFAULT_INTERACTIONS_PATH
        )
        self.interactions = self._load_interactions()
    
    def _load_interactions(self) -> Dict:
        """Load interaction history"""
        if self.history_path.exists():
            try:
                with self.history_path.open('r', encoding='utf-8') as file_handle:
                    return json.load(file_handle)
            except Exception:
                return {}
        return {}
    
    def _save_interactions(self):
        """Save interaction history"""
        try:
            with self.history_path.open('w', encoding='utf-8') as file_handle:
                json.dump(self.interactions, file_handle, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving interactions: {e}")
    
    def record_view(self, user_id: str, product_id: str):
        """
        Record product view
        
        Args:
            user_id: User identifier
            product_id: Product identifier
        """
        if user_id not in self.interactions:
            self.interactions[user_id] = {
                'views': [],
                'searches': [],
                'preferences': {}
            }
        
        self.interactions[user_id]['views'].append({
            'product_id': product_id,
            'timestamp': datetime.now().isoformat()
        })
        
        # Keep only last 50 views
        self.interactions[user_id]['views'] = self.interactions[user_id]['views'][-50:]
        
        self._save_interactions()
    
    def record_search(self, user_id: str, query: str):
        """
        Record search query
        
        Args:
            user_id: User identifier
            query: Search query
        """
        if user_id not in self.interactions:
            self.interactions[user_id] = {
                'views': [],
                'searches': [],
                'preferences': {}
            }
        
        self.interactions[user_id]['searches'].append({
            'query': query,
            'timestamp': datetime.now().isoformat()
        })
        
        # Keep only last 30 searches
        self.interactions[user_id]['searches'] = self.interactions[user_id]['searches'][-30:]
        
        self._save_interactions()
    
    def get_recommendations(self, user_id: str, limit: int = 5) -> List[Dict]:
        """
        Get personalized product recommendations
        
        Args:
            user_id: User identifier
            limit: Maximum number of recommendations
            
        Returns:
            List of recommended products
        """
        if user_id not in self.interactions:
            # Return popular products for new users
            return self._get_popular_products(limit)
        
        user_data = self.interactions[user_id]
        recommendations = []
        seen_ids = set()
        
        # 1. Recommend based on viewed products (similar items)
        viewed_products = user_data.get('views', [])
        if viewed_products:
            # Get last viewed product
            last_view = viewed_products[-1]
            last_product = self.db.get_product_by_id(last_view['product_id'])
            
            if last_product:
                # Find similar products (same category)
                similar = self.db.filter_by_category(last_product.get('category', ''))
                for product in similar:
                    pid = product.get('product_id')
                    if pid != last_product.get('product_id') and pid not in seen_ids:
                        recommendations.append(product)
                        seen_ids.add(pid)
                        if len(recommendations) >= limit:
                            return recommendations
        
        # 2. Recommend based on search history
        searches = user_data.get('searches', [])
        if searches and len(recommendations) < limit:
            # Use recent search terms
            recent_searches = searches[-3:]
            for search_record in recent_searches:
                query = search_record.get('query', '')
                results = self.db.search_products(query)
                for product in results:
                    pid = product.get('product_id')
                    if pid not in seen_ids:
                        recommendations.append(product)
                        seen_ids.add(pid)
                        if len(recommendations) >= limit:
                            return recommendations
        
        # 3. Fill with popular products if needed
        if len(recommendations) < limit:
            popular = self._get_popular_products(limit - len(recommendations))
            for product in popular:
                pid = product.get('product_id')
                if pid not in seen_ids:
                    recommendations.append(product)
        
        return recommendations[:limit]
    
    def _get_popular_products(self, limit: int = 5) -> List[Dict]:
        """
        Get popular products (based on availability and price)
        
        Args:
            limit: Maximum number of products
            
        Returns:
            List of popular products
        """
        all_products = self.db.get_all_products()
        
        # Score products based on availability and price
        scored = []
        for product in all_products:
            stock = product.get('stock_quantity', {})
            total_stock = sum(stock.values()) if isinstance(stock, dict) else 0
            
            if total_stock > 0:
                # Higher score for better availability
                score = total_stock
                scored.append((score, product))
        
        # Sort by score descending
        scored.sort(reverse=True, key=lambda x: x[0])
        
        return [product for _, product in scored[:limit]]
    
    def get_recommendations_by_price_range(self, user_id: str, 
                                          min_price: float, 
                                          max_price: float,
                                          limit: int = 5) -> List[Dict]:
        """
        Get recommendations within a price range
        
        Args:
            user_id: User identifier
            min_price: Minimum price
            max_price: Maximum price
            limit: Maximum number of recommendations
            
        Returns:
            List of recommended products in price range
        """
        # Get general recommendations
        recommendations = self.get_recommendations(user_id, limit * 2)
        
        # Filter by price
        filtered = [
            product for product in recommendations
            if min_price <= product.get('price', 0) <= max_price
        ]
        
        # If not enough, add from general product list
        if len(filtered) < limit:
            all_in_range = self.db.filter_by_price_range(min_price, max_price)
            seen_ids = {p.get('product_id') for p in filtered}
            
            for product in all_in_range:
                if product.get('product_id') not in seen_ids:
                    filtered.append(product)
                    if len(filtered) >= limit:
                        break
        
        return filtered[:limit]
    
    def clear_history(self, user_id: str):
        """
        Clear user interaction history
        
        Args:
            user_id: User identifier
        """
        if user_id in self.interactions:
            del self.interactions[user_id]
            self._save_interactions()
