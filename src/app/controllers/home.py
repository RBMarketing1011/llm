"""
Home Page Controller
Handles the logic for the home page endpoint.
"""

from flask import render_template

def home():
    """
    GET /
    Simple home page endpoint.
    """
    return render_template('index.html', title='Home Page')