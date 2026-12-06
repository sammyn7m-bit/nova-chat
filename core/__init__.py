from flask import Flask
from core.routes import web_bp


def create_app() -> Flask:
    """Initialize and configure the web server."""
    app = Flask(__name__)
    app.register_blueprint(web_bp)
    return app

