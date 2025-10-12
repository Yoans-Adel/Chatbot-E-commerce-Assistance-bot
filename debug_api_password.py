"""
Debug API password generation
Test different hash combinations to match PHP behavior
"""
import hashlib
from datetime import datetime

def test_hash_variants():
    """Test different ways to generate the hash"""
    current_time = datetime.now()
    secret = "BwwSecretKey2025"
    date_hour = current_time.strftime('%Y-%m-%d %H')
    
    print(f"Current time: {current_time}")
    print(f"Date hour format: {date_hour}")
    print(f"Secret key: {secret}")
    print("\n" + "="*60)
    
    # Variant 1: Secret + DateHour (no space)
    combined1 = f"{secret}{date_hour}"
    hash1 = hashlib.sha256(combined1.encode()).hexdigest()
    print(f"\n1. Secret + DateHour concatenated:")
    print(f"   Input: '{combined1}'")
    print(f"   Hash: {hash1}")
    
    # Variant 2: Just DateHour
    hash2 = hashlib.sha256(date_hour.encode()).hexdigest()
    print(f"\n2. Just DateHour:")
    print(f"   Input: '{date_hour}'")
    print(f"   Hash: {hash2}")
    
    # Variant 3: Secret with comma
    combined3 = f"{secret},{date_hour}"
    hash3 = hashlib.sha256(combined3.encode()).hexdigest()
    print(f"\n3. Secret,DateHour:")
    print(f"   Input: '{combined3}'")
    print(f"   Hash: {hash3}")
    
    # Variant 4: PHP-style hash (two parameters)
    # PHP: hash('sha256', 'BwwSecretKey2025', 'Y-m-d H')
    # This might mean: hash('sha256', 'BwwSecretKey2025' . 'Y-m-d H')
    combined4 = f"{secret}{date_hour.replace(' ', '')}"
    hash4 = hashlib.sha256(combined4.encode()).hexdigest()
    print(f"\n4. Secret + DateHour (no space in hour):")
    print(f"   Input: '{combined4}'")
    print(f"   Hash: {hash4}")
    
    # Variant 5: The one from Postman
    postman_hash = "4192b54d63a435f915f4ff315adf78aad1f65f93b4bd4a30e4b1bf6bbabdfc5c"
    print(f"\n5. Postman collection hash:")
    print(f"   Hash: {postman_hash}")
    
    # Try to reverse engineer when Postman hash was generated
    print(f"\n" + "="*60)
    print("Testing different date/hour combinations...")
    
    # Test October 11, 2025 (from Postman response date)
    test_dates = [
        "2025-10-11 12",
        "2025-10-11 11",
        "2025-10-11 13",
        "2025-10-11 14",
        "2025-10-12 04",
    ]
    
    for test_date in test_dates:
        combined = f"{secret}{test_date}"
        test_hash = hashlib.sha256(combined.encode()).hexdigest()
        match = "✅ MATCH!" if test_hash == postman_hash else ""
        print(f"   {test_date}: {test_hash[:20]}... {match}")

if __name__ == "__main__":
    test_hash_variants()
