"""
Chat Routes
Defines URL endpoints for chat features.
Similar to routes/chatRoutes.ts in Express.
"""
from flask import Blueprint
from app.controllers.chat import handle_chat, health_check

# Create a Blueprint (like Express Router)
chat_bp = Blueprint('chat', __name__)

# Define routes - these call controller functions
chat_bp.route('/chat', methods=['POST'])(handle_chat)
chat_bp.route('/health', methods=['GET'])(health_check)
