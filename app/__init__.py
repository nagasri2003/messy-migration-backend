from flask import Flask
from .models import db  # or correct relative path

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///yourdb.db'
    db.init_app(app)

    # register routes
    from .routes import bp
    app.register_blueprint(bp)

    return app
