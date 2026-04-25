from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail
from routes import init_routes
from models import db

mail = Mail()

def create_app():
    app = Flask(__name__)

    # Configuration
    app.config['SECRET_KEY'] = 'your_secret_key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///internships.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Mail configuration (Gmail example)
    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USERNAME'] = 'your_email@gmail.com'
    app.config['MAIL_PASSWORD'] = 'your_app_password'

    # ✅ Initialize extensions
    db.init_app(app)   # <--- IMPORTANT FIX
    mail.init_app(app)

    # ✅ Register routes
    init_routes(app, db, mail)

    return app


if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()  # ensures tables are created
    app.run(debug=True)
