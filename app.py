from flask import Flask, redirect, url_for
from config import Config
from database import db, bcrypt
from routes.auth import auth_bp
from routes.user import user_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)

    # Register Blueprints (routes)
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)

    # Root redirect to login
    @app.route('/')
    def index():
        return redirect(url_for('auth.login_page'))

    # Auto-creates the database tables on startup
    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)