
from flask import Blueprint, request, jsonify

students_bp = Blueprint("students", __name__)

# Temporary in-memory storage for practice
students = []
next_id = 1


def validate_student(data):
    if not isinstance(data, dict):
        return "Request body must be a JSON object"

    name = data.get("name")
    email = data.get("email")
    age = data.get("age")

    if not isinstance(name, str) or not name.strip():
        return "Name is required"

    if not isinstance(email, str) or "@" not in email:
        return "A valid email is required"

    if isinstance(age, bool) or not isinstance(age, int) or age <= 0:
        return "Age must be a positive integer"

    return None


# READ: Get all students
@students_bp.route("/", methods=["GET"])
def get_students():
    return jsonify({
        "message": "Students retrieved successfully",
        "data": students
    }), 200


# READ: Get one student
@students_bp.route("/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"data": student}), 200


# CREATE: Add a student
@students_bp.route("/", methods=["POST"])
def add_student():
    global next_id

    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    if any(s["email"] == data["email"] for s in students):
        return jsonify({"error": "Email already exists"}), 400

    student = {
        "id": next_id,
        "name": data["name"].strip(),
        "email": data["email"].strip(),
        "age": data["age"]
    }

    students.append(student)
    next_id += 1

    return jsonify({
        "message": "Student added successfully",
        "data": student
    }), 201


# UPDATE: Replace student details
@students_bp.route("/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    data = request.get_json(silent=True)
    error = validate_student(data)

    if error:
        return jsonify({"error": error}), 400

    if any(
        s["email"] == data["email"] and s["id"] != student_id
        for s in students
    ):
        return jsonify({"error": "Email already exists"}), 400

    student["name"] = data["name"].strip()
    student["email"] = data["email"].strip()
    student["age"] = data["age"]

    return jsonify({
        "message": "Student updated successfully",
        "data": student
    }), 200


# DELETE: Remove a student
@students_bp.route("/<int:student_id>", methods=["DELETE"])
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
