# Module Lab: Building Full CRUD RESTful APIs with Flask

## Learning Goals

- Implement RESTful API endpoints using Flask.
- Handle HTTP POST, PATCH, and DELETE methods to manage resource data.
- Accept and process JSON input using `request.get_json()`.
- Simulate persistent data using in-memory Python objects.
- Follow RESTful route conventions and return structured JSON responses.

## Introduction

In this lab, you will build a **Full CRUD API** to manage a list of events. The API will allow users to:

- Create new events using `POST`
- Update existing events using `PATCH`
- Delete events using `DELETE`

You'll simulate database-like behavior with in-memory Python class objects and respond to all client requests with properly formatted JSON and appropriate status codes.

This lab reinforces essential backend development skills including route design, data mutation, error handling, and RESTful conventions.

## Setup Instructions

### Fork and Clone the Repository

1. Go to the provided GitHub repository link.
2. Fork the repository to your GitHub account.
3. Clone the forked repository to your local machine:

```bash
git clone <repo-url>
cd course-8-module-5-flask-full-crud-api-lab
```

### Install Dependencies

Ensure Python is installed:

```bash
python --version
```

Install Flask and dependencies using pipenv:

```bash
pipenv install
pipenv shell
```

Or with pip:

```bash
pip install flask
```

## API Routes

### `GET /`
Returns a welcome message confirming the API is running.

**Response:**
```json
{
  "message": "Welcome to the Events API"
}
```

---

### `GET /events`
Returns a list of all events.

**Response:**
```json
[
  { "id": 1, "title": "Tech Meetup" },
  { "id": 2, "title": "Python Workshop" }
]
```

---

### `POST /events`
Creates a new event. Requires a JSON body with a `title` field.

**Request body:**
```json
{ "title": "Hackathon" }
```

**Response (201 Created):**
```json
{ "id": 3, "title": "Hackathon" }
```

**Error (400 Bad Request):**
```json
{ "error": "Title is required" }
```

---

### `PATCH /events/<id>`
Updates the title of an existing event.

**Request body:**
```json
{ "title": "Hackathon 2025" }
```

**Response (200 OK):**
```json
{ "id": 1, "title": "Hackathon 2025" }
```

**Error (404 Not Found):**
```json
{ "error": "Event not found" }
```

---

### `DELETE /events/<id>`
Deletes an event by ID.

**Response:** `204 No Content`

**Error (404 Not Found):**
```json
{ "error": "Event not found" }
```

---

## Tasks

### Task 1: Define the Problem

You're building a basic event management API. It should:

- Accept event creation via `POST /events`
- Allow updating event titles via `PATCH /events/<id>`
- Delete events using `DELETE /events/<id>`
- Respond with structured JSON and appropriate HTTP status codes

---

### Task 2: Determine the Design

The Flask API should be structured as follows:

- Use `@app.route()` with correct HTTP method decorators
- Accept input using `request.get_json()`
- Represent data using a custom `Event` class
- Store events in an in-memory list
- Use `jsonify()` for consistent JSON responses

---

### Task 3: Develop the Code

Create `app.py` and start with the following structure:

```python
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

# TODO: POST /events - Create a new event from JSON input
# TODO: PATCH /events/<id> - Update the title of an event
# TODO: DELETE /events/<id> - Remove an event from the list

if __name__ == "__main__":
    app.run(debug=True)
```

---

### Task 4: Document and Maintain

**Best Practices:**
- Use nouns in your route paths (`/events`).
- Keep route functions focused and readable.
- Return meaningful status codes:
  - `201 Created` for POST
  - `200 OK` or `204 No Content` for successful PATCH/DELETE
  - `404 Not Found` if a resource doesn't exist
- Use `jsonify()` for all JSON responses.
- Include in-line comments to explain logic and decisions.

---

## Considerations

**Input Validation**
- Challenge: What if the user submits no data or misses a required field?
- Solution: Check that `title` exists in the JSON body and return a `400` if missing.
- Trade-off: Adds error checking logic but protects API from invalid data.

**Duplicate Logic**
- Challenge: Searching for an event by ID is repeated.
- Solution: Consider writing a helper function to handle this pattern.
- Trade-off: Slight overhead now, but prepares for code reuse.

**Resource Not Found**
- Challenge: What happens if an event ID doesn't match any record?
- Solution: Respond with a `404` and a clear message.
- Trade-off: Adds conditional checks but improves frontend usability.

**Preparing for Scale**
- Challenge: A single file with all logic won't scale as features grow.
- Solution: Keep logic modular and plan for database integration later.
- Trade-off: Might feel premature now, but enables long-term flexibility.

---

## Conclusion

After completing this lab, you will:

✅ Know how to handle incoming JSON with Flask  
✅ Build routes that implement full CRUD behavior  
✅ Simulate persistent resource changes in memory  
✅ Return proper HTTP status codes and structured responses  

This is a critical step in your backend developer journey. Next up: persistent databases!
