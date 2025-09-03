from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allows frontend (index.html) to connect

# ===== Predefined dataset =====
students = [
    {"id": 1, "name": "Alice", "roll": "R-101", "status": "present"},
    {"id": 2, "name": "Bob", "roll": "R-102", "status": "absent"},
    {"id": 3, "name": "Charlie", "roll": "R-103", "status": "present"},
    {"id": 4, "name": "David", "roll": "R-104", "status": "absent"},
]

# ===== API Routes =====
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    return jsonify(student) if student else ("Not found", 404)

@app.route("/students", methods=["POST"])
def add_student():
    data = request.json
    new_id = max([s["id"] for s in students], default=0) + 1
    student = {
        "id": new_id,
        "name": data.get("name", f"Student {new_id}"),
        "roll": data.get("roll", f"R-{100+new_id}"),
        "status": data.get("status", "absent"),
    }
    students.append(student)
    return jsonify(student), 201

@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if not student:
        return ("Not found", 404)
    data = request.json
    student.update({k: v for k, v in data.items() if k in ["name", "roll", "status"]})
    return jsonify(student)

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    global students
    students = [s for s in students if s["id"] != student_id]
    return ("", 204)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
