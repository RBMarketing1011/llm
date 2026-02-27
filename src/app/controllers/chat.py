"""
Chat Controller
Handles the logic for chat-related endpoints.
Similar to chatController.ts in Express.
"""
from flask import request, jsonify
from app.services.chat import get_response


def handle_chat():
    """
    POST /api/v1/chat
    Receives a prompt, returns AI response.
    """
    data = request.json
    prompt = data.get("prompt", "")
    
    if not prompt:
        return jsonify({"error": "prompt is required"}), 400
    
    response = get_response(prompt)
    return jsonify({"response": response})


def health_check():
    """
    GET /api/v1/health
    Simple health check endpoint.
    """
    return jsonify({"status": "ok"})
