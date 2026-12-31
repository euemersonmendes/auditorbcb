"""Vercel entrypoint exposing the Flask app."""
from web_app.app import app

__all__ = ["app"]
