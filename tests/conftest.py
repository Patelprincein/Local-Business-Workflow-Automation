"""
pytest configuration — runs before any tests.

Forces mock mode so tests never accidentally call real Google Sheets
or OpenAI APIs, regardless of what's in the local .env file.
"""

import os

import pytest


def pytest_configure(config):
    """Set environment variables before any test module is imported."""
    os.environ.setdefault("MOCK_SHEETS", "true")
    os.environ.setdefault("MOCK_OPENAI", "true")
    os.environ.setdefault("APP_ENV", "test")
