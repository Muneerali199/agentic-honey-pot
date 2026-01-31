import json
import requests

# Test the honey-pot API
def test_honeypot_api():
    url = "http://localhost:5000/api/honeypot"
    
    headers = {
        "Content-Type": "application/json"
        # Note: API key is currently not required per documentation
    }
    
    # Test first message (scam detection)
    first_message_data = {
        "sessionId": "wertyu-dfghj-ertyui",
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
    
    print("Testing first message (scam detection)...")
    response = requests.post(url, headers=headers, json=first_message_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test follow-up message
    follow_up_data = {
        "sessionId": "wertyu-dfghj-ertyui",
        "message": {
            "sender": "scammer",
            "text": "Share your UPI ID to avoid account suspension.",
            "timestamp": "2026-01-21T10:17:10Z"
        },
        "conversationHistory": [
            {
                "sender": "scammer",
                "text": "Your bank account will be blocked today. Verify immediately.",
                "timestamp": "2026-01-21T10:15:30Z"
            },
            {
                "sender": "user",
                "text": "Why will my account be blocked?",
                "timestamp": "2026-01-21T10:16:10Z"
            }
        ],
        "metadata": {
            "channel": "SMS",
            "language": "English",
            "locale": "IN"
        }
    }
    
    print("\nTesting follow-up message...")
    response = requests.post(url, headers=headers, json=follow_up_data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    test_honeypot_api()