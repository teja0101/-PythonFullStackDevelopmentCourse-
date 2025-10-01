from flask import Blueprint, render_template, request
from models import Student
from extensions import db

student_bp = Blueprint("students", __name__)

@student_bp.route("/students/register", methods=["GET", "POST"])
def register_student():
    if request.method == "POST":
        name = request.form["name"]
        course = request.form["course"]
        s = Student(name=name, course=course)
        db.session.add(s)
        db.session.commit()
        return f"Student {name} registered for {course}"
    return render_template("login.html")

@student_bp.route("/students/dashboard")
def student_dashboard():
    students = Student.query.all()
    return render_template("dashboard.html", students=students)
