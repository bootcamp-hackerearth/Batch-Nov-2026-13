
from flask import Flask, jsonify, request

# Create Flask application
app = Flask(__name__)

# Temporary storage for tasks
tasks = []


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Task Management System"
    }), 200


# Display all tasks
@app.route("/api/tasks", methods=["GET"])
def show_tasks():

    return jsonify({
        "total_tasks": len(tasks),
        "data": tasks
    }), 200


# Add a new task
@app.route("/api/tasks", methods=["POST"])
def add_task():

    task_data = request.get_json(silent=True)

    # Check whether valid JSON was received
    if not isinstance(task_data, dict):
        return jsonify({
            "error": "Please send valid JSON data"
        }), 400

    # Read and validate task title
    title = task_data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({
            "error": "Task title cannot be empty"
        }), 400

    # Create a new task
    new_task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }

    # Store the task
    tasks.append(new_task)

    return jsonify({
        "message": "New task added successfully",
        "task_details": new_task
    }), 201


# Run the application
if __name__ == "__main__":
    app.run(debug=True)
