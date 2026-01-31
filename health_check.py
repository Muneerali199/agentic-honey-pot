import requests
import sys

def health_check():
    """Check if the honey-pot service is running"""
    try:
        response = requests.get("http://localhost:5000/health")
        if response.status_code == 200:
            print("✓ Service is healthy")
            return True
        else:
            print(f"✗ Service returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ Service is not accessible: {str(e)}")
        return False

def check_api_endpoint():
    """Test the main API endpoint"""
    headers = {
        "Content-Type": "application/json"
        # Note: API key is currently not required per documentation
    }

    # Test without API key to see if endpoint accepts requests
    try:
        response = requests.post(
            "http://localhost:5000/api/honeypot",
            headers=headers,
            json={
                "sessionId": "test-session",
                "message": {
                    "sender": "scammer",
                    "text": "Test message",
                    "timestamp": "2026-01-21T10:15:30Z"
                },
                "conversationHistory": [],
                "metadata": {
                    "channel": "SMS",
                    "language": "English",
                    "locale": "IN"
                }
            }
        )

        # Since API key is not required, we expect a 200 or other non-401 status
        if response.status_code != 401:
            print("✓ API endpoint is accessible without API key")
            return True
        else:
            print(f"✗ API key unexpectedly required - got status: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ Could not reach API endpoint: {str(e)}")
        return False

if __name__ == "__main__":
    print("Running health checks...")
    
    service_healthy = health_check()
    api_working = check_api_endpoint()
    
    if service_healthy and api_working:
        print("\n✓ All health checks passed!")
        sys.exit(0)
    else:
        print("\n✗ Some health checks failed!")
        sys.exit(1)