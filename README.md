# Agentic Honey-Pot for Scam Detection & Intelligence Extraction

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Flask](https://img.shields.io/badge/flask-2.3.3-red)
![License](https://img.shields.io/badge/license-MIT-green)

An AI-powered honeypot system that detects scam intent and autonomously engages scammers to extract valuable intelligence without revealing its detection capabilities.

## 🚀 Features

- **Scam Detection**: Advanced keyword-based detection for identifying fraudulent messages
- **AI Agent**: Autonomous agent that maintains believable human-like persona
- **Multi-turn Conversations**: Handles extended dialogues with scammers
- **Intelligence Extraction**: Identifies and extracts sensitive information (bank accounts, UPI IDs, links, phone numbers)
- **RESTful API**: Clean API interface for integration with other systems
- **Secure Communication**: API authentication with key-based security (currently optional)

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Intelligence Extraction**: Regular expressions and pattern matching
- **Communication**: JSON over HTTPS
- **Containerization**: Docker support

## 📋 API Usage

### Endpoint
`POST /api/honeypot`

### Headers
- `Content-Type: application/json`
- `X-API-Key: your-api-key` OR `Authorization: Bearer your-api-key`

### API Key
The default API key is: `sk-agentic-honey-pot-2026-final-key`
For production deployments, set your own API key as an environment variable: `HONEY_POT_API_KEY`

### Request Format

#### First Message (Start of Conversation)
```json
{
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
```

#### Follow-up Message
```json
{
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
```

### Response Format
```json
{
  "status": "success",
  "reply": "Why is my account being suspended?"
}
```

## 🎯 Intelligence Extraction

The system automatically identifies and extracts the following types of intelligence:

- Bank account numbers
- UPI IDs
- Phishing links
- Phone numbers
- Suspicious keywords

## 📞 Final Result Callback

Upon completing engagement with a scammer, the system sends extracted intelligence to the evaluation endpoint:

```
POST https://hackathon.guvi.in/api/updateHoneyPotFinalResult
Content-Type: application/json
```

### Payload Format
```json
{
  "sessionId": "abc123-session-id",
  "scamDetected": true,
  "totalMessagesExchanged": 18,
  "extractedIntelligence": {
    "bankAccounts": ["XXXX-XXXX-XXXX"],
    "upiIds": ["scammer@upi"],
    "phishingLinks": ["http://malicious-link.example"],
    "phoneNumbers": ["+91XXXXXXXXXX"],
    "suspiciousKeywords": ["urgent", "verify now", "account blocked"]
  },
  "agentNotes": "Scammer used urgency tactics and payment redirection"
}
```

## 🚦 Getting Started

### Prerequisites
- Python 3.8+
- pip package manager

### Local Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Agentic-Honey-Pot
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the server:
   ```bash
   python app.py
   ```

   The server will start on `http://localhost:5000`

### Vercel Deployment
1. Install Vercel CLI: `npm i -g vercel`
2. Login to Vercel: `vercel login`
3. Prepare your project (already done in this repo)
4. Deploy: `vercel --prod`

### Testing
Run the test suite:
```bash
python test_api.py
```

## 🐳 Docker Deployment

Build and run with Docker:
```bash
# Build the image
docker build -t agentic-honeypot .

# Run the container
docker run -p 5000:5000 agentic-honeypot
```

## 🛡️ Security & Ethics

- ❌ No impersonation of real individuals
- ❌ No illegal instructions
- ❌ No harassment
- ✅ Responsible data handling
- ✅ Ethical engagement practices

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, open an issue first to discuss what you would like to change.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For support, please open an issue in the repository.