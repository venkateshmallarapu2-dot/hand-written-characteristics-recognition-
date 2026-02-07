"""
Quick test script to verify prediction endpoint
"""
import requests
import json

API_URL = 'http://localhost:5000'

print("=" * 60)
print("Testing Character Recognition API")
print("=" * 60)

# Test 1: API Status
print("\n[Test 1] API Status...")
try:
    response = requests.get(f'{API_URL}/api')
    print(f"✅ Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 2: Health Check
print("\n[Test 2] Health Check...")
try:
    response = requests.get(f'{API_URL}/health')
    print(f"✅ Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"❌ Error: {e}")

# Test 3: Prediction with dummy image
print("\n[Test 3] Prediction Test...")
try:
    # Simple 1x1 white pixel PNG in base64
    dummy_image = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8/5+hHgAHggJ/PchI7wAAAABJRU5ErkJggg=='
    
    response = requests.post(
        f'{API_URL}/predict',
        json={'image': dummy_image},
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"✅ Status: {response.status_code}")
    result = response.json()
    print(f"Response: {json.dumps(result, indent=2)}")
    
    if 'prediction' in result:
        print(f"\n🎯 Predicted Character: {result['prediction']}")
        print(f"📊 Confidence: {result['confidence']*100:.2f}%")
        if 'characteristics' in result:
            print(f"📝 Type: {result['characteristics'].get('type', 'unknown')}")
        if 'demo_mode' in result:
            print(f"⚠️  Demo Mode: {result['demo_mode']}")
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "=" * 60)
print("Tests Complete!")
print("=" * 60)
