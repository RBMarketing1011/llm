# Makes 'app' a Python package
# This file can be empty, or it can initialize the Flask app

from flask import Flask

def create_app():
    """Application factory - creates and configures the Flask app."""
    app = Flask(__name__)
    
    # Register blueprints with /api/v1 prefix
    from app.routes.chat import chat_bp
    app.register_blueprint(chat_bp, url_prefix='/api/v1')
    
    return app
