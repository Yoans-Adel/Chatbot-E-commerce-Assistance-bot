"""
BWW Store API Client - With Timezone Support
Alternative version that tries Egypt timezone for password generation
"""

import hashlib
from datetime import datetime
import requests
import logging
from typing import Dict, List, Optional

try:
    import pytz
    PYTZ_AVAILABLE = True
except ImportError:
    PYTZ_AVAILABLE = False
    print("⚠️ pytz not installed. Run: pip install pytz")

logger = logging.getLogger(__name__)

class BWWAPIClient:
    """Client for BWW Store API with timezone-aware authentication"""
    
    BASE_URL = "https://api-v1.bww-store.com/api/v1"
    SECRET_KEY = "BwwSecretKey2025"
    
    # Timezone options
    TIMEZONE_OPTIONS = {
        'local': None,  # Use local system time
        'utc': 'UTC',
        'egypt': 'Africa/Cairo',  # Egypt timezone (UTC+2/UTC+3)
    }
    
    def __init__(self, timezone: str = 'egypt'):
        """
        Initialize API client with timezone option
        
        Args:
            timezone: 'local', 'utc', or 'egypt' (default: 'egypt')
        """
        self.session = requests.Session()
        self.timezone_choice = timezone
        
        if timezone != 'local' and not PYTZ_AVAILABLE:
            logger.warning(f"pytz not available, falling back to local time")
            self.timezone_choice = 'local'
    
    @staticmethod
    def generate_api_password(timezone: str = 'egypt') -> tuple[str, str]:
        """
        Generate time-based API password
        
        Args:
            timezone: 'local', 'utc', or 'egypt'
            
        Returns:
            tuple: (password_hash, timestamp_used)
        """
        # Get current time based on timezone
        if timezone == 'local' or not PYTZ_AVAILABLE:
            current_time = datetime.now()
            tz_name = "Local"
        elif timezone == 'utc':
            current_time = datetime.now(pytz.UTC)
            tz_name = "UTC"
        elif timezone == 'egypt':
            if PYTZ_AVAILABLE:
                egypt_tz = pytz.timezone('Africa/Cairo')
                current_time = datetime.now(egypt_tz)
                tz_name = "Egypt (Cairo)"
            else:
                current_time = datetime.now()
                tz_name = "Local (pytz unavailable)"
        else:
            current_time = datetime.now()
            tz_name = "Local"
        
        # Format: YYYY-MM-DD HH
        date_hour = current_time.strftime('%Y-%m-%d %H')
        
        # Generate hash: SECRET_KEY + date_hour
        combined = f"{BWWAPIClient.SECRET_KEY}{date_hour}"
        password_hash = hashlib.sha256(combined.encode()).hexdigest()
        
        logger.info(f"🔑 Generated password using {tz_name} time: {date_hour}")
        
        return password_hash, date_hour
    
    def _get_headers(self) -> Dict[str, str]:
        """Get request headers with dynamic password"""
        password, timestamp = self.generate_api_password(self.timezone_choice)
        
        return {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'X-API-PASSWORD': password,
        }
    
    def search_products(self, 
                       query: str = "", 
                       limit: int = 10,
                       **filters) -> List[Dict]:
        """
        Search products with optional filters
        
        Args:
            query: Search term
            limit: Maximum number of results
            **filters: Additional filters (category, colors, material, etc.)
            
        Returns:
            List of product dictionaries
        """
        endpoint = f"{self.BASE_URL}/filter-products"
        
        # Build request payload
        payload = {
            "query": query,
            "limit": limit
        }
        payload.update(filters)
        
        try:
            logger.info(f"🔍 Searching products: {payload}")
            
            response = self.session.post(
                endpoint,
                json=payload,
                headers=self._get_headers(),
                timeout=10
            )
            
            # Log response
            logger.info(f"📊 API Response: {response.status_code}")
            
            # Check if successful
            if response.status_code == 200:
                data = response.json()
                products = data.get('data', {}).get('products', [])
                logger.info(f"✅ Found {len(products)} products")
                return products
            else:
                logger.error(f"❌ API error: {response.status_code} - {response.text}")
                response.raise_for_status()
                
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ Request failed: {e}")
            raise
        
        return []


def test_all_timezones():
    """Test API with all timezone options"""
    print("=" * 60)
    print("🧪 Testing BWW Store API with Different Timezones")
    print("=" * 60)
    
    results = []
    
    for tz_name in ['local', 'utc', 'egypt']:
        print(f"\n{'='*60}")
        print(f"Testing with {tz_name.upper()} timezone...")
        print(f"{'='*60}")
        
        try:
            client = BWWAPIClient(timezone=tz_name)
            
            # Test search
            products = client.search_products(
                query="shirt",
                limit=3
            )
            
            result = {
                'timezone': tz_name,
                'success': True,
                'product_count': len(products),
                'products': products[:2] if products else []
            }
            
            print(f"✅ SUCCESS: Found {len(products)} products")
            if products:
                for p in products[:2]:
                    print(f"   - {p.get('name')} - {p.get('final_price')} EGP")
            
        except Exception as e:
            result = {
                'timezone': tz_name,
                'success': False,
                'error': str(e)
            }
            print(f"❌ FAILED: {e}")
        
        results.append(result)
    
    # Summary
    print(f"\n{'='*60}")
    print("📊 SUMMARY")
    print(f"{'='*60}")
    
    for r in results:
        status = "✅ SUCCESS" if r['success'] else "❌ FAILED"
        print(f"{r['timezone'].upper():10} : {status}")
        if r['success']:
            print(f"            Found {r['product_count']} products")
    
    # Find working timezone
    working = [r for r in results if r['success']]
    if working:
        print(f"\n🎉 Working timezone(s): {', '.join([r['timezone'].upper() for r in working])}")
        print(f"\n💡 Update bww_api_client.py to use: timezone='{working[0]['timezone']}'")
    else:
        print("\n⚠️ No timezone worked. Please contact BWW Store for correct credentials.")
    
    return results


if __name__ == "__main__":
    # First show password generation for all timezones
    print("\n🔐 Password Generation Test:")
    print("=" * 60)
    
    for tz in ['local', 'utc', 'egypt']:
        password, timestamp = BWWAPIClient.generate_api_password(tz)
        print(f"{tz.upper():10} | {timestamp} | {password[:16]}...")
    
    print("\n")
    
    # Run comprehensive test
    test_all_timezones()
