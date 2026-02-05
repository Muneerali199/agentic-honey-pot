# Development Guide

This guide provides technical details for developers who want to contribute to or extend the Agentic Honey-Pot system.

## Architecture Overview

The system consists of several key components:

1. **API Gateway** - Handles incoming requests with validation
2. **Scam Detection Engine** - Uses keyword-based detection to identify scam messages
3. **Conversation Manager** - Tracks multi-turn dialogues per session
4. **Intelligence Extractor** - Identifies and extracts sensitive information
5. **Response Generator** - Creates human-like responses to engage scammers
6. **GUVI Callback Handler** - Sends final intelligence to evaluation endpoint

## Key Classes and Functions

### IntelligenceExtractor
- Extracts bank accounts, UPI IDs, phishing links, phone numbers, and suspicious keywords
- Uses regex patterns for information extraction

### ConversationManager
- Maintains conversation history per session
- Tracks total messages exchanged

### Core Functions
- `detect_scam()` - Determines if a message is a scam based on keywords
- `generate_response()` - Creates believable responses to engage scammers
- `send_final_result()` - Sends extracted intelligence to GUVI endpoint

## Extending the System

### Adding New Scam Patterns
Update the `SCAM_KEYWORDS` list in `app.py` to detect new scam types.

### Improving Response Generation
Enhance the `generate_response()` function to create more sophisticated replies.

### Adding New Intelligence Types
Extend the `IntelligenceExtractor` class to identify additional types of sensitive information.

## Testing

Run the test suite:
```bash
python test_api.py
```

Run health checks:
```bash
python health_check.py
```

## Configuration

The system uses environment variables defined in the `.env` file:
- `HONEY_POT_API_KEY` - API authentication key (currently optional)
- `DEBUG` - Enable/disable debug mode
- `PORT` - Server port (default: 5000)

## Security Considerations

- The system currently doesn't require API keys but may in the future
- All extracted intelligence is handled responsibly
- No real personal information is used in responses