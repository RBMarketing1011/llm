"""
Tests for the chat service.
Run with: python -m pytest src/tests/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.chat import get_response


def test_get_response_returns_string():
    """Basic test - verify we get a string response."""
    response = get_response("Say hello")
    assert isinstance(response, str)
    assert len(response) > 0
