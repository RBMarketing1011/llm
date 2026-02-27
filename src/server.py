"""
Entry point - run with: python src/server.py
"""
import sys                      # System utilities
from pathlib import Path        # File path handling

# Add src/ to import path so "from app import ..." works
sys.path.insert(0, str(Path(__file__).parent))

# App factory function
from app import create_app

# Settings from config
from app.config import DEBUG, PORT

# Create Flask app instance
app = create_app()

# Only run server if this file is executed directly (not imported)
if __name__ == "__main__":
    app.run(debug=DEBUG, port=PORT)  # Start server on localhost:PORT with debug mode as configured
