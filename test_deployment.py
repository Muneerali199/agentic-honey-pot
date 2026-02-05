import requests
import json

def test_deployed_api(base_url, api_key):
    """
    Test the deployed Agentic Honey-Pot API
    """
    url = f"{base_url}/api/honeypot"
    
    headers = {
        "Content-Type": "application/json",
        "X-API-Key": api_key
    }
    
    # Test payload
    payload = {
        "sessionId": "test-session-123",
        "message": {
            "sender": "scammer",
            "text": "Your bank account will be blocked today. Verify immediately.",
            "timestamp": "2026-01-21T10:15:30Z"
        },
        "conversationHistory": [],
        "metadata": {
            "channel": "SMS",
            "language": "English",
            "locale": "IN"
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("\n✅ API Test Successful!")
            print(f"Reply received: {response.json().get('reply', 'N/A')}")
        else:
            print(f"\n❌ API Test Failed! Status: {response.status_code}")
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Error testing API: {str(e)}")

def test_health_check(base_url):
    """
    Test the health check endpoint
    """
    url = f"{base_url}/health"
    
    try:
        response = requests.get(url)
        print(f"Health Check Status: {response.status_code}")
        print(f"Health Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            print("✅ Health Check Passed!")
        else:
            print(f"❌ Health Check Failed! Status: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error testing health check: {str(e)}")

if __name__ == "__main__":
    # Replace with your actual deployed URL
    DEPLOYED_URL = "YOUR_DEPLOYED_URL_HERE"  # e.g., "https://your-app.onrender.com"
    API_KEY = "sk-agentic-honey-pot-2026-final-key"
    
    print("Testing deployed Agentic Honey-Pot API")
    print("="*50)
    
    print(f"Testing health check at: {DEPLOYED_URL}/health")
    test_health_check(DEPLOYED_URL)
    
    print(f"\nTesting API endpoint at: {DEPLOYED_URL}/api/honeypot")
    test_deployed_api(DEPLOYED_URL, API_KEY)