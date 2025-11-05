from datetime import datetime

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config.from_object("app.config.Config")

    db.init_app(app)

    with app.app_context():
        from app import models  # noqa: F401
        db.create_all()

        from app.routes import bp as main_bp
        app.register_blueprint(main_bp)

    @app.context_processor
    def inject_global_values():
        return {"current_year": datetime.now().year}

    return app
