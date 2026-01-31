# Agentic Honey-Pot Setup and Usage Guide

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Docker (optional, for containerized deployment)

## Quick Start

### 1. Clone or download the project
```bash
# Navigate to the project directory
cd Agentic-Honey-Pot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Edit the `.env` file to set your API key:
```bash
HONEY_POT_API_KEY=your-actual-secret-api-key-here
```

### 4. Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## Docker Deployment

### 1. Build the Docker Image
```bash
docker build -t agentic-honeypot .
```

### 2. Run the Container
```bash
docker run -p 5000:5000 -e HONEY_POT_API_KEY=your-actual-secret-api-key-here agentic-honeypot
```

## API Usage

### Endpoint
`POST /api/honeypot`

### Headers
- `Content-Type: application/json`
- Note: API key is currently not required per documentation, though it may be required in the future

### Request Body (First Message)
```json
{
  "sessionId": "unique-session-id",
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

### Request Body (Follow-up Message)
```json
{
  "sessionId": "unique-session-id",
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

## Testing the API

Run the test script to verify functionality:
```bash
python test_api.py
```

## Project Structure
```
Agentic-Honey-Pot/
├── app.py                 # Main application
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── Dockerfile             # Docker configuration
├── README.md              # Project overview
├── ARCHITECTURE.md        # System architecture
├── setup.py               # Setup script
├── start.sh               # Startup script
├── test_api.py           # API testing script
├── config/               # Configuration files
├── data/                 # Data storage
├── logs/                 # Log files
└── ...
```

## Configuration

### Environment Variables
- `HONEY_POT_API_KEY`: Secret API key for authentication
- `DEBUG`: Enable/disable debug mode (true/false)
- `PORT`: Port to run the application on (default: 5000)

### Customizing Scam Detection
Modify the `SCAM_KEYWORDS` list in `app.py` to adjust detection sensitivity.

## Monitoring and Logs

The application will log:
- Incoming requests
- Scam detection results
- Conversation history
- GUVI callback attempts

## Security Notes

- Keep your API key secure and never commit it to version control
- Monitor access logs for unauthorized usage
- Regularly update dependencies to address security vulnerabilities
- The system follows ethical guidelines and does not impersonate real individuals

## Troubleshooting

### Common Issues
1. **401 Unauthorized**: Check that your API key is correctly set in the request header
2. **400 Bad Request**: Verify that your request body matches the expected format
3. **Connection Errors**: Ensure the application is running and accessible

### Debugging Tips
- Enable DEBUG mode in the .env file for more detailed logging
- Check the application logs for error messages
- Verify network connectivity to the GUVI callback endpoint

## Production Deployment

For production use:
1. Use a proper WSGI server like Gunicorn
2. Implement rate limiting
3. Add proper logging and monitoring
4. Use a production-grade database for session storage
5. Implement HTTPS/TLS encryption