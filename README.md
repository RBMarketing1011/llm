# Ollama Chat

A simple web app that provides a chat interface to Ollama's local LLM.

## Setup

1. Install Ollama: https://ollama.com
2. Pull a model: `ollama pull llama3.2:1b`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `python src/server.py`
5. Open http://localhost:5000

## Project Structure

```
llm/
├── src/                 # All source code
│   ├── server.py        # Entry point - run this to start
│   ├── app/             # Application package
│   │   ├── __init__.py  # Creates the Flask app
│   │   ├── config.py    # Configuration settings
│   │   ├── routes.py    # HTTP endpoints
│   │   └── services/    # Business logic
│   │       └── chat.py  # Ollama integration
│   └── tests/           # Test files
│       └── test_chat.py
├── requirements.txt     # Dependencies
└── .env                 # Environment variables (not committed)
```

## Configuration

Set these in `.env` or as environment variables:

- `OLLAMA_MODEL` - Model to use (default: `llama3.2:1b`)
- `PORT` - Server port (default: `5000`)
- `FLASK_DEBUG` - Enable debug mode (default: `true`)
