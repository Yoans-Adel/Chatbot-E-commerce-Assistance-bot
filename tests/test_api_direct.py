"""
Test BWW API directly with different authentication methods
"""
import requests
import json
import hashlib
from datetime import datetime

API_URL = "https://api-v1.bww-store.com/api/v1/filter-products"
SECRET_KEY = "BwwSecretKey2025"

def generate_api_password():
    """Generate dynamic API password using UTC time"""
    current_time = datetime.utcnow()  # USE UTC TIME!
    date_hour = current_time.strftime('%Y-%m-%d %H')
    combined = f"{SECRET_KEY}{date_hour}"
    api_password = hashlib.sha256(combined.encode()).hexdigest()
    print(f"🔑 Generated password for UTC time: {date_hour}")
    print(f"🔐 Password hash: {api_password[:20]}...")
    return api_password

def test_api_method_1():
    """Test with X-API-PASSWORD header (dynamic)"""
    print("🧪 Test 1: X-API-PASSWORD header (dynamic)")
    api_password = generate_api_password()
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "X-API-PASSWORD": api_password,
        "Accept-Language": "ar"
    }
    
    body = {"colors": ["white", "red"]}
    
    try:
        response = requests.post(API_URL, headers=headers, json=body, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Found {len(data.get('data', {}).get('products', []))} products")
            return True
    except Exception as e:
        print(f"❌ Error: {e}")
    return False


def test_api_method_2():
    """Test without authentication"""
    print("\n🧪 Test 2: No authentication")
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Accept-Language": "ar"
    }
    
    body = {}
    
    try:
        response = requests.post(API_URL, headers=headers, json=body, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Found {len(data.get('data', {}).get('products', []))} products")
            return True
    except Exception as e:
        print(f"❌ Error: {e}")
    return False


def test_api_method_3():
    """Test with GET instead of POST"""
    print("\n🧪 Test 3: GET request (should fail - wrong method)")
    api_password = generate_api_password()
    headers = {
        "Accept": "application/json",
        "X-API-PASSWORD": api_password,
        "Accept-Language": "ar"
    }
    
    try:
        response = requests.get(API_URL, headers=headers, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Success! Found {len(data.get('data', {}).get('products', []))} products")
            return True
    except Exception as e:
        print(f"❌ Error: {e}")
    return False


def test_simple_search():
    """Test with simple search term"""
    print("\n🧪 Test 4: Simple search with dynamic password")
    api_password = generate_api_password()
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "X-API-PASSWORD": api_password,
        "Accept-Language": "en"
    }
    
    body = {"search": "shirt"}
    
    try:
        response = requests.post(API_URL, headers=headers, json=body, timeout=10)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:500]}")
        if response.status_code == 200:
            data = response.json()
            products = data.get('data', {}).get('products', [])
            print(f"✅ Success! Found {len(products)} products")
            if products:
                print(f"   First product: {products[0]['name']}")
            return True
    except Exception as e:
        print(f"❌ Error: {e}")
    return False


if __name__ == "__main__":
    print("=" * 60)
    print("🔧 BWW API Direct Testing")
    print("=" * 60)
    
    test_api_method_1()
    test_api_method_2()
    test_api_method_3()
    test_simple_search()
    
    print("\n" + "=" * 60)
    print("📝 Note: If all tests fail with 401, the API password may have changed")
    print("or additional authentication is required.")
    print("=" * 60)
