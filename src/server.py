"""
Entry point - run this file to start the app.

Usage:
    python src/server.py
"""

# =============================================================================
# IMPORTS
# =============================================================================

# sys: Lets us modify Python's behavior, like where it looks for modules
import sys

# Path: Makes working with file paths easier (cross-platform)
from pathlib import Path

# =============================================================================
# PATH SETUP
# =============================================================================

# __file__ = the path to THIS file (server.py)
# Path(__file__) = converts it to a Path object
# .parent = gets the folder containing this file (src/)
# str(...) = converts back to a string
# sys.path = list of folders Python searches when you do "import something"
# .insert(0, ...) = add src/ to the FRONT of that list
#
# WHY? Without this, "from app import ..." would fail because Python
# doesn't know where "app" is. This tells Python: "look in src/ for modules"
sys.path.insert(0, str(Path(__file__).parent))

# =============================================================================
# APP IMPORTS (must come AFTER path setup)
# =============================================================================

# Import the create_app function from src/app/__init__.py
# This function builds and configures our Flask application
from app import create_app

# Import configuration values from src/app/config.py
# DEBUG = whether to show detailed errors (True for development)
# PORT = which port to run on (default 5000)
from app.config import DEBUG, PORT

# =============================================================================
# CREATE THE APP
# =============================================================================

# Call the factory function to create our Flask app instance
# This sets up routes, middleware, etc.
app = create_app()

# =============================================================================
# RUN THE SERVER
# =============================================================================

# __name__ is a special Python variable:
# - If you run "python server.py" directly, __name__ == "__main__"  
# - If you import this file from elsewhere, __name__ == "server"
#
# This check means: "only start the server if this file is run directly"
# (not when it's imported by tests or other code)
if __name__ == "__main__":
    # app.run() starts Flask's built-in development server
    # debug=True: Auto-reload when code changes, show detailed errors
    # port=5000: Listen on http://localhost:5000
    app.run(debug=DEBUG, port=PORT)
