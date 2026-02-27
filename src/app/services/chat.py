"""
Chat service - handles all Ollama interactions.
This separates the AI logic from the web routes.
"""
import ollama
import random
from app.config import MODEL_NAME


def get_response(prompt: str) -> str:
    """Send a prompt to Ollama and return the response."""
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": f"Be creative and varied. Random seed: {random.randint(1,99999)}"},
            {"role": "user", "content": prompt}
        ],
        options={"temperature": 1.5}
    )
    return response["message"]["content"]
