from flask import Flask, jsonify, request

app = Flask(__name__)

# Event class
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory data store
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# GET / - welcome message so users know the API is running
@app.route("/", methods=["GET"])
def welcome():
    return jsonify({"message": "Welcome to the Events API"}), 200

# GET /events - return all events as a list
@app.route("/events", methods=["GET"])
def get_events():
    # loop through events and convert each one to a dict
    events_list = [e.to_dict() for e in events]
    return jsonify(events_list), 200

# POST /events - Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json()

    # make sure the request has a title field
    if data is None or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # figure out the next id by finding the max
    new_id = max(e.id for e in events) + 1

    new_event = Event(new_id, data["title"])
    events.append(new_event)

    # return 201 Created with the new event
    return jsonify(new_event.to_dict()), 201

# PATCH /events/<id> - Update the title of an event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    # look for the event in the list
    event = None
    for e in events:
        if e.id == event_id:
            event = e
            break

    if event is None:
        return jsonify({"error": "Event not found"}), 404

    data = request.get_json()

    # make sure title is provided
    if data is None or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    event.title = data["title"]

    return jsonify(event.to_dict()), 200

# DELETE /events/<id> - Remove an event from the list
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    # look for the event in the list
    event = None
    for e in events:
        if e.id == event_id:
            event = e
            break

    if event is None:
        return jsonify({"error": "Event not found"}), 404

    events.remove(event)

    # 204 means success but no content to return
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)
