from flask import Blueprint, render_template, request, redirect
from models import User,Notice
from extensions import db, bcrypt

dash_bp = Blueprint('dash', __name__)

# =========================
# DASHBOARDS
# =========================

@dash_bp.route('/student')
def student():
    return render_template('student.html')


@dash_bp.route('/teacher')
def teacher():
    return render_template('teacher.html')


@dash_bp.route('/admin')
def admin():

    total_students = User.query.filter_by(role='student').count()

    total_teachers = User.query.filter_by(role='teacher').count()

    total_admins = User.query.filter_by(role='admin').count()

    return render_template(
        'admin.html',
        total_students=total_students,
        total_teachers=total_teachers,
        total_admins=total_admins
    )


@dash_bp.route('/superadmin')
def superadmin():
    return render_template('superadmin.html')


# =========================
# ADD STUDENT
# =========================

@dash_bp.route('/add-student', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        student = User(
            name=name,
            email=email,
            password=bcrypt.generate_password_hash(password).decode('utf-8'),
            role='student',
            college_id=1,
            branch_id=1
        )

        db.session.add(student)
        db.session.commit()

        return redirect('/students')

    return render_template('add_student.html')

# =========================
# ADD TEACHER
# =========================

@dash_bp.route('/add-teacher', methods=['GET', 'POST'])
def add_teacher():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        teacher = User(
            name=name,
            email=email,
            password=bcrypt.generate_password_hash(password).decode('utf-8'),
            role='teacher',
            college_id=1,
            branch_id=1
        )

        db.session.add(teacher)
        db.session.commit()

        return redirect('/teachers')

    return render_template('add_teacher.html')

@dash_bp.route('/teachers')
def teachers():

    teachers = User.query.filter_by(role='teacher').all()

    return render_template(
        'teachers.html',
        teachers=teachers
    )

# =========================
# ADD NOTICE
# =========================
@dash_bp.route('/add-notice', methods=['GET','POST'])
def add_notice():

    if request.method == 'POST':

        title = request.form['title']
        message = request.form['message']

        notice = Notice(
            title=title,
            message=message,
            college_id=1,
            branch_id=1
        )

        db.session.add(notice)
        db.session.commit()

        return redirect('/notices')

    return render_template('add_notice.html')
# =========================
# VIEW ALL STUDENTS
# =========================

@dash_bp.route('/students')
def view_students():

    students = User.query.filter_by(role='student').all()

    return render_template(
        'students.html',
        students=students
    )

@dash_bp.route('/delete-student/<int:id>')
def delete_student(id):

    student = User.query.get_or_404(id)

    db.session.delete(student)

    db.session.commit()

    return redirect('/students')

# =========================
# VIEW TEACHERS Route
# =========================


@dash_bp.route('/teachers')
def view_teachers():

    teachers = User.query.filter_by(role='teacher').all()

    return render_template(
        'teachers.html',
        teachers=teachers
    )

@dash_bp.route('/delete-teacher/<int:id>')
def delete_teacher(id):

    teacher = User.query.get_or_404(id)

    db.session.delete(teacher)
    db.session.commit()

    return redirect('/teachers')

# =========================
# VIEW NOTICES Route
# =========================
@dash_bp.route('/notices')
def notices():

    notices = Notice.query.all()

    return render_template(
        'notices.html',
        notices=notices
    )