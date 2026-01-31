# Agentic Honey-Pot Architecture Documentation

## System Components

### 1. API Gateway
- Handles incoming requests with authentication
- Validates request format and required fields
- Routes messages to appropriate handlers

### 2. Scam Detection Engine
- Uses keyword-based detection for initial identification
- Analyzes message content for scam indicators
- Maintains a configurable list of scam keywords

### 3. Conversation Manager
- Tracks conversation history per session
- Manages multi-turn dialogues
- Stores all exchanges for analysis

### 4. Intelligence Extractor
- Identifies and extracts sensitive information:
  - Bank account numbers
  - UPI IDs
  - Phishing links
  - Phone numbers
  - Suspicious keywords
- Uses regex patterns for extraction

### 5. Response Generator
- Creates human-like responses to engage scammers
- Adapts responses based on message content
- Maintains believable persona

### 6. GUVI Callback Handler
- Sends final intelligence results to evaluation endpoint
- Formats data according to required schema
- Handles callback errors gracefully

## Data Flow

1. Incoming message arrives at `/api/honeypot` endpoint
2. Authentication verified with x-api-key header
3. Message validated for required fields
4. Conversation history updated
5. Scam detection performed on message content
6. If scam detected:
   - Response generated to engage scammer
   - Response added to conversation history
   - Intelligence extracted from all messages
7. If conversation threshold reached:
   - Final intelligence sent to GUVI endpoint
8. Response returned to caller

## Security Considerations

- API key authentication is currently not required but may be implemented in the future
- Input validation to prevent injection attacks
- Rate limiting should be implemented in production
- Sensitive data handling follows ethical guidelines

## Scalability Notes

- Session data stored in-memory (consider Redis for production)
- Stateless design allows horizontal scaling
- GUVI callback should be resilient to failures
- Logging implemented for monitoring and debugging

## Error Handling

- Invalid API keys return 401 Unauthorized
- Malformed requests return 400 Bad Request
- Internal errors return 500 Server Error
- GUVI callback failures logged but don't affect main flow