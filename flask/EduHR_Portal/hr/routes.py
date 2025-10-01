from flask import Blueprint, jsonify
from models import Employee
from extensions import db

hr_bp = Blueprint("hr", __name__)

@hr_bp.route("/hr/add/<name>/<role>")
def add_employee(name, role):
    emp = Employee(name=name, role=role)
    db.session.add(emp)
    db.session.commit()
    return f"Employee {name} added!"

@hr_bp.route("/hr/list")
def list_employees():
    employees = Employee.query.all()
    return jsonify([{"id": e.id, "name": e.name, "role": e.role} for e in employees])
