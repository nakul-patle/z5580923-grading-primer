from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this


def error_response(message):
    return jsonify({"error": message}), 404


def parse_mark(value, default=None):
    if value is None:
        return default
    try:
        mark = int(value)
    except (TypeError, ValueError):
        return None
    if mark < 0 or mark > 100:
        return None
    return mark
    # replace with your implementation


@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    # TODO: replace with your implementation. This is a mock response
    students = db.get_all_students()
    return jsonify(students), 200
    # replace with your implementation


@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body - replace with your implementation
    student_data = request.get_json(silent=True) or {}

    name = student_data.get("name")
    course = student_data.get("course")
    mark = parse_mark(student_data.get("mark"), default=0)

    if not name or not course or mark is None:
        return error_response("Invalid student data")

    student = db.insert_student(name, course, mark)
    return jsonify(student), 200
    # replace with your implementation


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    student_data = request.get_json(silent=True) or {}
    mark = parse_mark(student_data.get(
        "mark")) if "mark" in student_data else None

    if "mark" in student_data and mark is None:
        return error_response("Invalid mark")

    student = db.update_student(
        student_id,
        name=student_data.get("name"),
        course=student_data.get("course"),
        mark=mark,
    )

    if student is None:
        return error_response("Student not found")

    return jsonify(student), 200
    # replace with your implementation


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    deleted = db.delete_student(student_id)

    if deleted is None:
        return error_response("Student not found")

    return jsonify(deleted), 200
    # replace with your implementation


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    students = db.get_all_students()
    marks = [student["mark"]
             for student in students if student["mark"] is not None]
    if not marks:
        return jsonify({
            "count": 0,
            "average": 0,
            "min": None,
            "max": None,
        }), 200

    return jsonify({
        "count": len(marks),
        "average": sum(marks) / len(marks),
        "min": min(marks),
        "max": max(marks),
    }), 200
    # replace with your implementation


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
