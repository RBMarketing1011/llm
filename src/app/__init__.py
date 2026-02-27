# Makes 'app' a Python package
# This file can be empty, or it can initialize the Flask app

from flask import Flask
from app.config import DATABASE_URL
from app.database import db

def create_app():
    """Application factory - creates and configures the Flask app."""
    app = Flask(__name__)
    
    # Database config
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize database
    db.init_app(app)
    
    # Create tables
    with app.app_context():
        from app.database import models  # Import models so they're registered
        db.create_all()
    
    # Register blueprints with /api/v1 prefix
    from app.routes.chat import chat_bp
    app.register_blueprint(chat_bp, url_prefix='/api/v1')
    from app.routes.home import home_bp
    app.register_blueprint(home_bp)
    
    return app
