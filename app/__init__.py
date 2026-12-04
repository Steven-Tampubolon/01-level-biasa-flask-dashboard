from flask import Flask
from app.settings import Settings
from app.views import bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Settings)
    app.register_blueprint(bp)
    return app
