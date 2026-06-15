from flask import Blueprint, render_template

dash_bp = Blueprint('dash', __name__)

@dash_bp.route('/student')
def student():
    return render_template('student.html')

@dash_bp.route('/teacher')
def teacher():
    return render_template('teacher.html')

@dash_bp.route('/admin')
def admin():
    return render_template('admin.html')

@dash_bp.route('/superadmin')
def superadmin():
    return render_template('superadmin.html')