from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail

db = SQLAlchemy()
mail = Mail()

def create_app():
    app = Flask(__name__)

    # Load Config
    app.config.from_object("app.config.Config")

    # Init Extensions
    db.init_app(app)
    mail.init_app(app)

    # Register Routes
    from app.routes import main
    app.register_blueprint(main)

    return app
