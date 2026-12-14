
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inventory.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "inventory-secret-key"

    db.init_app(app)
    migrate.init_app(app, db)

    from app.models import Inventory
    from app.routes import inventory_bp

    app.register_blueprint(inventory_bp)

    return app
