"""
Chat service - handles all Ollama interactions.
This separates the AI logic from the web routes.
"""
import ollama
from app.config import MODEL_NAME


def get_response(prompt: str) -> str:
    """Send a prompt to Ollama and return the response."""
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]
