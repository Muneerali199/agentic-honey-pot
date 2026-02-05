# System Architecture

## Component Overview

The Agentic Honey-Pot system is built with a modular architecture consisting of the following components:

### 1. API Layer
- Flask-based REST API
- Request validation and routing
- JSON response formatting

### 2. Business Logic Layer
- Scam detection algorithms
- Conversation management
- Response generation
- Intelligence extraction

### 3. Data Management Layer
- In-memory session storage
- Conversation history tracking
- Intelligence aggregation

### 4. External Integration Layer
- GUVI callback endpoint communication
- Error handling for external services

## Data Flow

```
Incoming Message → Validation → Scam Detection → Intelligence Extraction → Response Generation → Reply
```

## Key Classes

### IntelligenceExtractor
Handles extraction of sensitive information from messages using regex patterns.

### ConversationManager
Manages conversation state and history per session ID.

## Scalability Considerations

- Current implementation uses in-memory storage (suitable for demo purposes)
- For production, consider implementing Redis or database-backed session storage
- The system is designed to be horizontally scalable

## Security Model

- API authentication (currently optional)
- Input sanitization
- Ethical engagement guidelines enforcement