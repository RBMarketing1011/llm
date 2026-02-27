"""
Configuration settings.
Loads from environment variables with sensible defaults.
"""
import os

# Model to use - can be overridden with environment variable
MODEL_NAME = os.getenv("OLLAMA_MODEL", "llama3.2:1b")

# Flask settings
DEBUG = os.getenv("FLASK_DEBUG", "true").lower() == "true"
PORT = int(os.getenv("PORT", 5000))

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://llm_user:llm_password@localhost:5432/llm_db")
