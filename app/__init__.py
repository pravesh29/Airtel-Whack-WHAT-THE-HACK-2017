import os

from flask import Flask
from flask.ext.socketio import SocketIO

socketio = SocketIO()


def create_app(debug=False):
    app = Flask(__name__, static_folder='wit/static')
    app.debug = debug
    app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET_KEY', 'dev-only-change-me')

    from .main import main as main_blueprint
    from .wit import wit as wit_ai_blueprint
    app.register_blueprint(main_blueprint)
    app.register_blueprint(wit_ai_blueprint)

    socketio.init_app(app)
    return app
