from flask import Flask, redirect
from config import Config
from extensions import db, login_manager, bcrypt
from models import User

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    from routes.auth_routes import auth_bp
    from routes.dashboard_routes import dash_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dash_bp)

    with app.app_context():
        db.create_all()

    return app


app = create_app()


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route("/")
def home():
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)