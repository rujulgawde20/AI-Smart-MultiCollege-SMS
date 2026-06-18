from flask import Blueprint, render_template, request, redirect
from models import User,Notice,Note,Quiz,Result
from extensions import db, bcrypt
from werkzeug.utils import secure_filename
from groq import Groq
from dotenv import load_dotenv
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

    notices = Notice.query.order_by(Notice.id.desc()).all()

    return render_template(
        'teacher.html',
        notices=notices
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
# ADD STUDENT AND VIEW QUIZZES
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

@dash_bp.route('/student-quizzes')
def student_quizzes():

    quizzes = Quiz.query.all()

    return render_template(
        'student_quizzes.html',
        quizzes=quizzes
    )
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
# VIEW And Delete ALL STUDENTS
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
# VIEW And Delete TEACHERS Route AND Quizzes and Results and Leaderboard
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

@dash_bp.route('/teacher-quizzes')
def teacher_quizzes():
    return render_template('view_quizzes.html')


@dash_bp.route('/teacher-results')
def teacher_results():
    return render_template('results.html')


@dash_bp.route('/teacher-leaderboard')
def teacher_leaderboard():
    return render_template('leaderboard.html')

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