import os

from flask import Flask
from flask_migrate import Migrate
from dotenv import load_dotenv

from .extensions import db, jwt, cors, ma
from .models import *
from .routes.health import health_bp
from .routes.users import users_bp

load_dotenv("app/.env")
migrate = Migrate()

def create_app(test_config=None):
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL") or "sqlite:///finance_tracker.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY") or "jwt_secret_key_"

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app)
    ma.init_app(app)

    app.register_blueprint(health_bp)
    app.register_blueprint(users_bp)    

    return app