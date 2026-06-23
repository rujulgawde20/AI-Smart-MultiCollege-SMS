from flask import Blueprint, render_template, request, redirect,jsonify,url_for,flash
from models import User,Notice,Note,Quiz,Result,Assignment,Attendance
from extensions import db, bcrypt
from werkzeug.utils import secure_filename
from groq import Groq
from dotenv import load_dotenv
from werkzeug.utils import secure_filename
from datetime import datetime

from flask import send_from_directory
import os
load_dotenv()
print(os.getenv("GROQ_API_KEY"))

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

dash_bp = Blueprint('dash', __name__)

# =========================
# DASHBOARDS
# =========================

@dash_bp.route('/student')
def student():

    notices = Notice.query.order_by(Notice.id.desc()).limit(5).all()

    return render_template(
        'student.html',
        notices=notices
    )

@dash_bp.route('/teacher')
def teacher():

    notices = Notice.query.order_by(
        Notice.id.desc()
    ).all()

    total_students = User.query.filter_by(
        role='student'
    ).count()

    total_quizzes = Quiz.query.count()

    total_results = Result.query.count()

    branch_id = request.args.get('branch_id')
    semester = request.args.get('semester')
    division = request.args.get('division')

    students_query = User.query.filter_by(
        role='student'
    )

    if branch_id:
        students_query = students_query.filter_by(
            branch_id=branch_id
        )

    if semester:
        students_query = students_query.filter_by(
            semester=semester
        )

    if division:
        students_query = students_query.filter_by(
            division=division
        )

    filtered_students = students_query.all()

    # Computer Science

    cs_a = User.query.filter_by(
        role='student',
        branch_id=1,
        division='A'
    ).count()

    cs_b = User.query.filter_by(
        role='student',
        branch_id=1,
        division='B'
    ).count()

    cs_c = User.query.filter_by(
        role='student',
        branch_id=1,
        division='C'
    ).count()

    cs_total = cs_a + cs_b + cs_c

    # Information Technology

    it_a = User.query.filter_by(
        role='student',
        branch_id=2,
        division='A'
    ).count()

    it_b = User.query.filter_by(
        role='student',
        branch_id=2,
        division='B'
    ).count()

    it_c = User.query.filter_by(
        role='student',
        branch_id=2,
        division='C'
    ).count()

    it_total = it_a + it_b + it_c

    # Electrical Engineering

    ee_a = User.query.filter_by(
        role='student',
        branch_id=3,
        division='A'
    ).count()

    ee_b = User.query.filter_by(
        role='student',
        branch_id=3,
        division='B'
    ).count()

    ee_c = User.query.filter_by(
        role='student',
        branch_id=3,
        division='C'
    ).count()

    ee_total = ee_a + ee_b + ee_c

    return render_template(
        'teacher.html',
        notices=notices,
        total_students=total_students,
        total_quizzes=total_quizzes,
        total_results=total_results,
        filtered_students=filtered_students,

        cs_a=cs_a,
        cs_b=cs_b,
        cs_c=cs_c,
        cs_total=cs_total,

        it_a=it_a,
        it_b=it_b,
        it_c=it_c,
        it_total=it_total,

        ee_a=ee_a,
        ee_b=ee_b,
        ee_c=ee_c,
        ee_total=ee_total
    )

@dash_bp.route('/admin')
def admin():

    total_students = User.query.filter_by(role='student').count()

    total_teachers = User.query.filter_by(role='teacher').count()

    total_admins = User.query.filter_by(role='admin').count()
    active_notices = Notice.query.count()
    return render_template(
        'admin.html',
        total_students=total_students,
        total_teachers=total_teachers,
        total_admins=total_admins,
        active_notices=active_notices
    )


@dash_bp.route('/superadmin')
def superadmin():
    return render_template('superadmin.html')


# =========================
# ADD STUDENT AND VIEW QUIZZES AND ASSIGNMENTS
# =========================

@dash_bp.route('/add-student', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        roll_no = request.form['roll_no']
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        branch_id = request.form['branch_id']
        semester = request.form['semester']
        division = request.form['division']

        student = User(
            name=name,
            email=email,
            password=bcrypt.generate_password_hash(password).decode('utf-8'),
            roll_no=roll_no,
            semester=semester,
            division=division,
            role='student',
            college_id=1,
            branch_id=branch_id
        )

        db.session.add(student)
        db.session.commit()

        return redirect('/students')

    return render_template('add_student.html')

@dash_bp.route('/student-quizzes')
def student_quizzes():

    quizzes = Quiz.query.all()

    return render_template(
        'student_quizzes.html',
        quizzes=quizzes
    )

@dash_bp.route('/student-assignments')
def student_assignments():

    assignments = Assignment.query.order_by(
        Assignment.id.desc()
    ).all()

    return render_template(
        'student_assignments.html',
        assignments=assignments
    )
# =========================
# ADD TEACHER
# =========================

@dash_bp.route('/add-teacher', methods=['GET', 'POST'])
def add_teacher():

    if request.method == 'POST':
        roll_no = request.form['roll_no']
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        branch_id = request.form['branch_id']

        teacher = User(
            roll_no=roll_no,
            name=name,
            email=email,
            password=bcrypt.generate_password_hash(password).decode('utf-8'),
            role='teacher',
            branch_id=branch_id,
            college_id=1
        )

        db.session.add(teacher)
        db.session.commit()

        return redirect('/teachers')

    return render_template('add_teacher.html')

# =========================
# ADD and Edit NOTICE 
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

@dash_bp.route('/edit-notice/<int:id>', methods=['GET','POST'])
def edit_notice(id):

    notice = Notice.query.get_or_404(id)

    if request.method == 'POST':

        notice.title = request.form['title']
        notice.message = request.form['message']

        db.session.commit()

        return redirect('/notices')

    return render_template(
        'edit_notice.html',
        notice=notice
    )
# =========================
# VIEW And Delete ALL STUDENTS AND Note Route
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

@dash_bp.route('/student-notes')
def student_notes():

    notes = Note.query.all()

    return render_template(
        'notes.html',
        notes=notes
    )

# ====================================================================================================
# VIEW And Delete TEACHERS Route AND Quizzes and Results and Leaderboard AND Notes 
# ====================================================================================================
@dash_bp.route('/teachers')
def teachers():

    teachers = User.query.filter_by(
        role='teacher'
    ).all()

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

@dash_bp.route('/teacher-quizzes')
def teacher_quizzes():
    return render_template('view_quizzes.html')


@dash_bp.route('/teacher-results')
def teacher_results():
    return render_template('results.html')


@dash_bp.route('/teacher-leaderboard')
def teacher_leaderboard():
    return render_template('leaderboard.html')

@dash_bp.route('/teacher-notes')
def teacher_notes():

    notes = Note.query.all()

    return render_template(
        'notes.html',
        notes=notes
    )

@dash_bp.route('/teacher-upload-notes', methods=['GET', 'POST'])
def teacher_upload_notes():

    if request.method == 'POST':

        title = request.form['title']

        uploaded_file = request.files['file']

        if uploaded_file:

            filename = uploaded_file.filename

            uploaded_file.save(
                os.path.join(
                    'static/uploads',
                    filename
                )
            )

            note = Note(
                title=title,
                file=filename,
                college_id=1,
                branch_id=1
            )

            db.session.add(note)
            db.session.commit()

            return redirect('/notes')

    return render_template('teacher_upload_notes.html')
# =========================
# VIEW And Delete NOTICES Route
# =========================
@dash_bp.route('/notices')
def notices():

    notices = Notice.query.all()

    return render_template(
        'notices.html',
        notices=notices
    )

@dash_bp.route('/delete-notice/<int:id>')
def delete_notice(id):

    notice = Notice.query.get_or_404(id)

    db.session.delete(notice)
    db.session.commit()

    return redirect('/notices')

# =========================
# Add Upload Route Notes and View Notes Page and Delete Notes
# =========================

@dash_bp.route('/upload-notes', methods=['GET', 'POST'])
def upload_notes():

    if request.method == 'POST':

        title = request.form['title']

        file = request.files['file']

        filename = secure_filename(file.filename)

        file.save(
            os.path.join(
                'static/uploads',
                filename
            )
        )

        note = Note(
            title=title,
            file=filename,
            college_id=1,
            branch_id=1
        )

        db.session.add(note)
        db.session.commit()

        return redirect('/notes')

    return render_template('add_note.html')

@dash_bp.route('/notes')
def notes():

    notes = Note.query.all()

    return render_template(
        'notes.html',
        notes=notes
    )

@dash_bp.route('/delete-note/<int:id>')
def delete_note(id):

    note = Note.query.get_or_404(id)

    db.session.delete(note)
    db.session.commit()

    return redirect('/notes')

#=========================
#Create Route for Quizzes
#=========================
@dash_bp.route('/add-quiz', methods=['GET', 'POST'])
def add_quiz():

    if request.method == 'POST':

        title = request.form['title']
        question = request.form['question']

        option1 = request.form['option1']
        option2 = request.form['option2']
        option3 = request.form['option3']
        option4 = request.form['option4']

        answer = request.form['answer']

        quiz = Quiz(
            title=title,
            question=question,
            option1=option1,
            option2=option2,
            option3=option3,
            option4=option4,
            answer=answer,
            college_id=1,
            branch_id=1
        )

        db.session.add(quiz)
        db.session.commit()

        return redirect('/view-quizzes')

    return render_template('add_quiz.html')


#=========================
#VIEW QUIZZES AND DELETE QUIZZES
#=========================
@dash_bp.route('/view-quizzes')
def view_quizzes():

    quizzes = Quiz.query.all()

    print("TOTAL QUIZZES =", len(quizzes))

    return render_template(
        'quizzes.html',
        quizzes=quizzes
    )
#=========================
# EDIT QUIZ
#=========================

@dash_bp.route('/edit-quiz/<int:id>', methods=['GET', 'POST'])
def edit_quiz(id):

    quiz = Quiz.query.get_or_404(id)

    if request.method == 'POST':

        quiz.title = request.form['title']
        quiz.question = request.form['question']

        quiz.option1 = request.form['option1']
        quiz.option2 = request.form['option2']
        quiz.option3 = request.form['option3']
        quiz.option4 = request.form['option4']

        quiz.answer = request.form['answer']

        db.session.commit()

        return redirect('/view-quizzes')

    return render_template(
        'edit_quiz.html',
        quiz=quiz
    )

@dash_bp.route('/delete-quiz/<int:id>')
def delete_quiz(id):

    quiz = Quiz.query.get_or_404(id)

    db.session.delete(quiz)
    db.session.commit()

    return redirect('/view-quizzes')

# =========================

# ATTEMPT QUIZ

# =========================
@dash_bp.route('/attempt-quiz/<int:id>', methods=['GET', 'POST'])
def attempt_quiz(id):

    quiz = Quiz.query.get_or_404(id)

    if request.method == 'POST':

        selected_answer = request.form['answer']

        if selected_answer == quiz.answer:
            score = 1
        else:
            score = 0

        result = Result(
            student_name='Student',
            quiz_id=quiz.id,
            score=score,
            college_id=1,
            branch_id=1
        )

        db.session.add(result)
        db.session.commit()

        return render_template(
            'quiz_result.html',
            score=score,
            quiz=quiz
        )

    return render_template(
        'attempt_quiz.html',
        quiz=quiz
    )

# Admin Result Page
@dash_bp.route('/results')
def results():

    results = Result.query.all()

    return render_template(
        'results.html',
        results=results
    )

# Leadership Board Route

@dash_bp.route('/leaderboard')
def leaderboard():

    results = Result.query.order_by(
        Result.score.desc()
    ).all()

    return render_template(
        'leaderboard.html',
        results=results
    )

# =========================
# AI QUIZ GENERATOR
# =========================
@dash_bp.route('/ai-quiz', methods=['GET', 'POST'])
def ai_quiz():

    if request.method == 'POST':

        topic = request.form['topic']

        prompt = f"""
Generate ONE multiple choice question on {topic}.

Return EXACTLY in this format:

Question: ...

A. ...
B. ...
C. ...
D. ...

Answer: A
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        quiz_text = response.choices[0].message.content
        print(quiz_text)

        lines = quiz_text.split("\n")

        question = ""
        option1 = ""
        option2 = ""
        option3 = ""
        option4 = ""
        answer = ""

        for line in lines:

            line = line.strip()

            if line.startswith("Question:"):
                question = line.replace("Question:", "").strip()

            elif line.startswith("A."):
                option1 = line.replace("A.", "").strip()

            elif line.startswith("B."):
                option2 = line.replace("B.", "").strip()

            elif line.startswith("C."):
                option3 = line.replace("C.", "").strip()

            elif line.startswith("D."):
                option4 = line.replace("D.", "").strip()

            elif line.startswith("Answer:"):

                correct = line.replace("Answer:", "").strip()

                if correct.startswith("A"):
                    answer = option1

                elif correct.startswith("B"):
                    answer = option2

                elif correct.startswith("C"):
                    answer = option3

                elif correct.startswith("D"):
                    answer = option4

                else:
                    answer = correct

        quiz = Quiz(
            title=topic,
            question=question,
            option1=option1,
            option2=option2,
            option3=option3,
            option4=option4,
            answer=answer,
            college_id=1,
            branch_id=1
        )
        print("Question:", question)
        db.session.add(quiz)
        db.session.commit()
        print("TOTAL QUIZZES:", Quiz.query.count())
        return redirect('/view-quizzes')

    return render_template('ai_quiz.html')

#---------------------
# Analytics Route
#---------------------
@dash_bp.route('/analytics')
def analytics():

    total_students = User.query.filter_by(role='student').count()
    total_teachers = User.query.filter_by(role='teacher').count()
    total_quizzes = Quiz.query.count()
    total_notices = Notice.query.count()

    total_attempts = Result.query.count()

    highest_result = Result.query.order_by(Result.score.desc()).first()

    if highest_result:
        highest_score = highest_result.score
        top_student = highest_result.student_name
    else:
        highest_score = 0
        top_student = "N/A"

    all_results = Result.query.all()

    if all_results:
        average_score = round(
            sum(r.score for r in all_results) / len(all_results),
            2
        )
    else:
        average_score = 0

    return render_template(
        'analytics.html',
        total_students=total_students,
        total_teachers=total_teachers,
        total_quizzes=total_quizzes,
        total_notices=total_notices,
        total_attempts=total_attempts,
        highest_score=highest_score,
        average_score=average_score,
        top_student=top_student
    )

#---------------------
# QUERRY Assignment Route AND ADD ASSIGNMENT AND DOWNLOAD,EDIT,DELETE ASSIGNMENT 
#---------------------
@dash_bp.route('/assignments')
def assignments():

    assignments = Assignment.query.order_by(
        Assignment.id.desc()
    ).all()

    return render_template(
        'assignments.html',
        assignments=assignments
    )

@dash_bp.route('/add-assignment', methods=['GET', 'POST'])
def add_assignment():

    if request.method == 'POST':

        print("POST HIT")

        title = request.form['title']
        description = request.form['description']
        due_date = request.form['due_date']

        print(title)

        file = request.files.get('assignment_file')

        filename = None

        if file and file.filename:

            filename = secure_filename(file.filename)

            upload_folder = os.path.join('static', 'uploads')

            os.makedirs(upload_folder, exist_ok=True)

            file.save(
                os.path.join(
                    upload_folder,
                    filename
                )
            )

        assignment = Assignment(
            title=title,
            description=description,
            due_date=due_date,
            file_name=filename
        )

        db.session.add(assignment)
        db.session.commit()

        print("SAVED")

        return redirect('/assignments')

    return render_template('add_assignment.html')

@dash_bp.route('/download-assignment/<filename>')
def download_assignment(filename):

    return send_from_directory(
        'static/uploads',
        filename,
        as_attachment=True
    )

@dash_bp.route('/edit-assignment/<int:id>', methods=['GET', 'POST'])
def edit_assignment(id):

    assignment = Assignment.query.get_or_404(id)

    if request.method == 'POST':

        assignment.title = request.form['title']
        assignment.description = request.form['description']
        assignment.due_date = request.form['due_date']

        file = request.files.get('assignment_file')

        if file and file.filename:

            filename = secure_filename(file.filename)

            upload_folder = os.path.join(
                'static',
                'uploads'
            )

            os.makedirs(upload_folder, exist_ok=True)

            file.save(
                os.path.join(
                    upload_folder,
                    filename
                )
            )

            assignment.file_name = filename

        db.session.commit()

        return redirect('/assignments')

    return render_template(
        'edit_assignment.html',
        assignment=assignment
    )

@dash_bp.route('/delete-assignment/<int:id>')
def delete_assignment(id):

    assignment = Assignment.query.get_or_404(id)

    db.session.delete(assignment)
    db.session.commit()

    return redirect('/assignments')

@dash_bp.route('/delete-assignment-file/<int:id>')
def delete_assignment_file(id):

    assignment = Assignment.query.get_or_404(id)

    assignment.file_name = None

    db.session.commit()

    return redirect(
        f'/edit-assignment/{id}'
    )
    
#-------------------------
# AI Chatbot Route AND ADD AI Route(Chatting)
#-------------------------    

@dash_bp.route('/ai-chat')
def ai_chat():
    return render_template('ai_chat.html')

@dash_bp.route('/ask-ai', methods=['POST'])
def ask_ai():

    question = request.json['question']

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """
You are Runati AI Study Assistant.

Help college students with:

* Programming
* DBMS
* Operating Systems
* Computer Networks
* Data Structures
* Web Development
* Projects
* Assignments
* Interview Preparation

Return answers in clean HTML format.

Rules:

* Use <h3> for headings
* Use <ul><li> for bullet points
* Use <pre><code> for code examples
* For programming questions provide complete code
* For theory questions explain in simple language
* For assignments provide detailed answers
* Do NOT use Markdown
* Do NOT use **bold**
* Do NOT use ### headings
* Keep answers clean and professional
"""
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    answer = response.choices[0].message.content

    return jsonify({
        "answer": answer
    })

#-------------------------------------------------------------------------
#Attendance Route AND SAVE ATTENDANCE Route AND ATTENDANCE REPORT Route
#----------------------------------------------------------------------
@dash_bp.route('/attendance')
def attendance():

    branch_id = request.args.get('branch_id')
    semester = request.args.get('semester')
    division = request.args.get('division')

    query = User.query.filter_by(role='student')

    if branch_id:
        query = query.filter_by(branch_id=branch_id)

    if semester:
        query = query.filter_by(semester=semester)

    if division:
        query = query.filter_by(division=division)

    students = query.all()

    return render_template(
        'attendance.html',
        students=students
    )

@dash_bp.route('/save-attendance', methods=['POST'])
def save_attendance():
    print("FORM DATA:")
    print(request.form)
    attendance_date = request.form.get('attendance_date')

    print("DATE =", attendance_date)

    for key, value in request.form.items():

        if key.startswith('attendance_') and key != 'attendance_date':

            student_id = int(key.split('_')[1])

            status = value

            existing = Attendance.query.filter_by(
                student_id=student_id,
                date=attendance_date
            ).first()

            if existing:
                existing.status = status
            else:
                attendance = Attendance(
                    student_id=student_id,
                    date=attendance_date,
                    status=status
                )

                db.session.add(attendance)   

    db.session.commit()

    flash("Attendance Saved Successfully", "success")

    return redirect(url_for('dash.attendance'))

@dash_bp.route('/attendance-report')
def attendance_report():

    roll_no = request.args.get('roll_no')
    semester = request.args.get('semester')
    division = request.args.get('division')
    branch_id = request.args.get('branch_id')
    attendance_date = request.args.get('attendance_date')

    records = Attendance.query.order_by(
        Attendance.date.desc()
    ).all()

    report_data = []

    for record in records:

        student = User.query.get(record.student_id)

        if not student:
            continue

        # Filters

        if roll_no and roll_no.lower() not in student.roll_no.lower():
            continue

        if semester and student.semester != semester:
            continue

        if division and student.division != division:
            continue

        if branch_id and str(student.branch_id) != branch_id:
            continue

        if attendance_date and record.date != attendance_date:
            continue

        report_data.append({
            'roll_no': student.roll_no,
            'name': student.name,
            'date': record.date,
            'status': record.status
        })

    total_records = len(report_data)

    present_count = len([
        r for r in report_data
        if r['status'] == 'Present'
    ])

    absent_count = len([
        r for r in report_data
        if r['status'] == 'Absent'
    ])

    late_count = len([
        r for r in report_data
        if r['status'] == 'Late'
    ])

    return render_template(
        'attendance_report.html',
        records=report_data,
        total_records=total_records,
        present_count=present_count,
        absent_count=absent_count,
        late_count=late_count
    )