"""
Home controller for the Flask application. This module defines the routes and logic for the home page endpoint only.
"""

from flask import Blueprint
from app.controllers.home import home

# Create a Blueprint for home routes
home_bp = Blueprint('home', __name__)
home_bp.route('/', methods=['GET'])(home)