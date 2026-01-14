from flask import Flask
from flask_cors import CORS
from app.database import db
from app.scheduler import start_scheduler

def create_app():
    app = Flask(__name__)
    CORS(app)  # Enable CORS for all routes

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///events.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        return {"message": "Event Collector API is running"}, 200

    from app.routes.events import events_bp
    app.register_blueprint(events_bp)

    start_scheduler()   # 👈 START BACKGROUND JOB

    return app
