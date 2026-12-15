
from flask import Blueprint, jsonify, request

student_bp = Blueprint(
    "students",
    __name__,
    url_prefix="/api/students"
)

# In-memory student storage
students = [
    {
        "id": 1,
        "name": "Rahul",
        "email": "rahul@example.com"
    },
    {
        "id": 2,
        "name": "Priya",
        "email": "priya@example.com"
    }
]

next_id = 3


def validate_student(data):
    if not isinstance(data, dict):
        return "Request body must be a JSON object"

    name = data.get("name")
    email = data.get("email")

    if not isinstance(name, str) or not name.strip():
        return "Name is required"

    if not isinstance(email, str) or not email.strip():
        return "Email is required"

    if "@" not in email or "." not in email:
        return "Enter a valid email address"

    return None


# GET all students
@student_bp.route("/", methods=["GET"])
def get_students():
    return jsonify({
        "message": "Students retrieved successfully",
        "data": students
    }), 200


# GET student by ID
@student_bp.route("/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"data": student}), 200


# POST create student
@student_bp.route("/", methods=["POST"])
def create_student():
    global next_id

    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    if any(s["email"] == data["email"].strip() for s in students):
        return jsonify({"error": "Email already exists"}), 400

    student = {
        "id": next_id,
        "name": data["name"].strip(),
        "email": data["email"].strip()
    }

    students.append(student)
    next_id += 1

    return jsonify({
        "message": "Student created successfully",
        "data": student
    }), 201


# PUT update student
@student_bp.route("/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    email = data["email"].strip()

    if any(
        s["email"] == email and s["id"] != student_id
        for s in students
    ):
        return jsonify({"error": "Email already exists"}), 400

    student["name"] = data["name"].strip()
    student["email"] = email

    return jsonify({
        "message": "Student updated successfully",
        "data": student
    }), 200


# DELETE student
@student_bp.route("/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    students.remove(student)

    return jsonify({
        "message": "Student deleted successfully"
    }), 200
