import os
from flask import Flask, request, jsonify
import requests
import re
from datetime import datetime
from collections import defaultdict
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Configuration
from dotenv import dotenv_values
config = dotenv_values(".env")  # Load variables from .env file specifically
API_KEY = config.get('HONEY_POT_API_KEY', os.environ.get('HONEY_POT_API_KEY', 'your-default-api-key'))
print(f"DEBUG: Loaded API_KEY = {API_KEY}")  # Debug print
GUVI_CALLBACK_URL = "https://hackathon.guvi.in/api/updateHoneyPotFinalResult"

# Simple scam detection keywords
SCAM_KEYWORDS = [
    'bank account', 'blocked', 'verify', 'urgent', 'immediately', 
    'UPI', 'transfer', 'payment', 'suspension', 'security code',
    'verification', 'confirm', 'PIN', 'password', 'login'
]

class IntelligenceExtractor:
    def __init__(self):
        self.bank_accounts = []
        self.upi_ids = []
        self.phishing_links = []
        self.phone_numbers = []
        self.suspicious_keywords = []

    def extract_intelligence(self, text):
        # Extract bank account numbers (simple pattern)
        bank_account_pattern = r'\b\d{4}-?\d{4}-?\d{4}\b'
        self.bank_accounts.extend(re.findall(bank_account_pattern, text))
        
        # Extract UPI IDs
        upi_pattern = r'\b[\w.-]+@[\w.-]+\b'
        upi_matches = re.findall(upi_pattern, text)
        # Filter for likely UPI IDs
        upi_matches = [match for match in upi_matches if '@' in match and '.' in match.split('@')[1]]
        self.upi_ids.extend(upi_matches)
        
        # Extract phishing links
        link_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
        self.phishing_links.extend(re.findall(link_pattern, text))
        
        # Extract phone numbers
        phone_pattern = r'\+?\d[\d\s\-\(\)]{7,}\d'
        self.phone_numbers.extend(re.findall(phone_pattern, text))
        
        # Extract suspicious keywords
        for keyword in SCAM_KEYWORDS:
            if keyword.lower() in text.lower():
                self.suspicious_keywords.append(keyword)

class ConversationManager:
    def __init__(self):
        self.sessions = defaultdict(list)
    
    def add_message(self, session_id, message):
        self.sessions[session_id].append(message)
    
    def get_session_history(self, session_id):
        return self.sessions[session_id]
    
    def get_total_messages(self, session_id):
        return len(self.sessions[session_id])

conversation_manager = ConversationManager()

def detect_scam(text):
    """Simple scam detection based on keywords"""
    text_lower = text.lower()
    for keyword in SCAM_KEYWORDS:
        if keyword.lower() in text_lower:
            return True
    return False

def generate_response(text, conversation_history):
    """Generate a human-like response to engage the scammer"""
    text_lower = text.lower()
    
    # Simple response logic based on message content
    if 'bank account' in text_lower or 'blocked' in text_lower:
        return "Why is my account being blocked? I haven't done anything wrong."
    elif 'verify' in text_lower or 'confirm' in text_lower:
        return "What do I need to verify and how?"
    elif 'UPI' in text_lower or 'transfer' in text_lower:
        return "How do I make the transfer? Is this secure?"
    elif 'urgent' in text_lower or 'immediately' in text_lower:
        return "Why is it urgent? Can I verify this with my bank first?"
    elif 'security code' in text_lower or 'PIN' in text_lower:
        return "Where do I find the security code? Is this safe to share?"
    else:
        # Generic response if no specific trigger found
        return "Can you explain more about this? I want to make sure this is legitimate."

def send_final_result(session_id, scam_detected, total_messages, intelligence_extractor, agent_notes=""):
    """Send final intelligence result to GUVI evaluation endpoint"""
    payload = {
        "sessionId": session_id,
        "scamDetected": scam_detected,
        "totalMessagesExchanged": total_messages,
        "extractedIntelligence": {
            "bankAccounts": list(set(intelligence_extractor.bank_accounts)),
            "upiIds": list(set(intelligence_extractor.upi_ids)),
            "phishingLinks": list(set(intelligence_extractor.phishing_links)),
            "phoneNumbers": list(set(intelligence_extractor.phone_numbers)),
            "suspiciousKeywords": list(set(intelligence_extractor.suspicious_keywords))
        },
        "agentNotes": agent_notes
    }
    
    try:
        response = requests.post(
            GUVI_CALLBACK_URL,
            json=payload,
            timeout=5
        )
        print(f"Final result sent to GUVI. Status: {response.status_code}")
    except Exception as e:
        print(f"Failed to send final result to GUVI: {str(e)}")

@app.route('/api/honeypot', methods=['POST'])
def honeypot_endpoint():
    # Check for API key in header
    api_key = request.headers.get('X-API-Key') or request.headers.get('Authorization')
    
    # For Authorization header, extract the key if it follows Bearer format
    if api_key and api_key.startswith('Bearer '):
        api_key = api_key[7:]
    elif api_key and api_key.startswith('ApiKey '):
        api_key = api_key[7:]
    
    if not api_key or api_key != API_KEY:
        return jsonify({"error": "Invalid or missing API key"}), 401
    
    # Validate request body
    if not request.is_json:
        return jsonify({"error": "Request must be JSON"}), 400

    data = request.get_json()

    # Validate required fields
    if 'sessionId' not in data or 'message' not in data:
        return jsonify({"error": "Missing required fields"}), 400
    
    session_id = data['sessionId']
    message = data['message']
    conversation_history = data.get('conversationHistory', [])
    metadata = data.get('metadata', {})
    
    # Add current message to conversation history
    conversation_manager.add_message(session_id, message)
    
    # Initialize intelligence extractor
    intelligence_extractor = IntelligenceExtractor()
    
    # Process current message for intelligence
    intelligence_extractor.extract_intelligence(message['text'])
    
    # Check if this is a scam
    is_scam = detect_scam(message['text'])
    
    # If this is the first message and it's detected as a scam, initialize the agent
    if len(conversation_history) == 0 and is_scam:
        # Generate a response to engage the scammer
        reply = generate_response(message['text'], conversation_history)
        
        # Add the generated response to the conversation history
        user_reply = {
            "sender": "user",
            "text": reply,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
        conversation_manager.add_message(session_id, user_reply)
        
        return jsonify({
            "status": "success",
            "reply": reply
        })
    
    # If this is a follow-up message
    elif len(conversation_history) > 0:
        # Process all messages in the conversation for intelligence
        for msg in conversation_history:
            intelligence_extractor.extract_intelligence(msg['text'])
        
        # Check if the conversation contains scam indicators
        all_text = message['text']
        for hist_msg in conversation_history:
            all_text += " " + hist_msg['text']
        
        is_scam = detect_scam(all_text)
        
        if is_scam:
            # Generate a response to continue engaging
            reply = generate_response(message['text'], conversation_history)
            
            # Add the generated response to the conversation history
            user_reply = {
                "sender": "user",
                "text": reply,
                "timestamp": datetime.utcnow().isoformat() + "Z"
            }
            conversation_manager.add_message(session_id, user_reply)
            
            # Check if we've reached a stopping condition (e.g., enough intelligence gathered)
            total_messages = conversation_manager.get_total_messages(session_id)
            if total_messages >= 10:  # Arbitrary threshold for demonstration
                agent_notes = "Conversation concluded after reaching message limit"
                send_final_result(
                    session_id, 
                    True, 
                    total_messages, 
                    intelligence_extractor, 
                    agent_notes
                )
            
            return jsonify({
                "status": "success",
                "reply": reply
            })
        else:
            # If not a scam, don't engage further
            return jsonify({
                "status": "success",
                "reply": None
            })
    
    # If first message isn't a scam, don't engage
    return jsonify({
        "status": "success",
        "reply": None
    })

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)