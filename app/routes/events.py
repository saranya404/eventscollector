from flask import Blueprint, jsonify, request
from app.models.event import Event
from app import db

events_bp = Blueprint("events", __name__)

# GET API: Fetch all events
@events_bp.route("/api/events", methods=["GET"])
def get_events():
    events = Event.query.all()
    result = [event.to_dict() for event in events]
    return jsonify(result)


from datetime import datetime

@events_bp.route("/api/events/upcoming")
def upcoming_events():
    now = datetime.now()
    events = Event.query.filter(Event.datetime >= now).all()
    return jsonify([e.to_dict() for e in events])


# POST API: Add new event
@events_bp.route("/api/events", methods=["POST"])
def add_event():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "Invalid JSON"}), 400

        if not data.get("name") or not data.get("datetime"):
            return jsonify({"error": "Name and datetime required"}), 400

        new_event = Event(
            name=data["name"].strip(),
            category=data.get("category", ""),
            datetime=data["datetime"].strip(),
            platform=data.get("platform", ""),
            link=data.get("link", ""),
            mode=data.get("mode", ""),
            source=data.get("source", "")
        )

        db.session.add(new_event)
        db.session.commit()

        return jsonify(new_event.to_dict()), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Internal server error"}), 500
