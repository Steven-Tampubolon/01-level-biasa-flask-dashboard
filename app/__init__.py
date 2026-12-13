from flask import Flask
from app.settings import Settings
from app.views import web


def create_app():
    app = Flask(__name__)
    app.config.from_object(Settings)
    app.register_blueprint(web)
    return app
