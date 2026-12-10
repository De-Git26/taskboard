"""TaskBoard: a tiny task-tracking API used to learn GitHub."""
from flask import Flask

from .routes import bp
from .store import TaskStore


def create_app():
    app = Flask(__name__)
    app.config["STORE"] = TaskStore()
    app.register_blueprint(bp)
    return app
