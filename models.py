from extensions import db
from flask_login import UserMixin

class College(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

class Branch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    college_id = db.Column(db.Integer, db.ForeignKey('college.id'))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(255))
    role = db.Column(db.String(50))
    college_id = db.Column(db.Integer, db.ForeignKey('college.id'))
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'))

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    file = db.Column(db.String(300))

    college_id = db.Column(db.Integer, db.ForeignKey('college.id'))
    branch_id = db.Column(db.Integer, db.ForeignKey('branch.id'))


class Quiz(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200))

    question = db.Column(db.Text)

    option1 = db.Column(db.String(200))
    option2 = db.Column(db.String(200))
    option3 = db.Column(db.String(200))
    option4 = db.Column(db.String(200))

    answer = db.Column(db.String(200))

    college_id = db.Column(
        db.Integer,
        db.ForeignKey('college.id')
    )

    branch_id = db.Column(
        db.Integer,
        db.ForeignKey('branch.id')
    )

class Result(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    student_name = db.Column(db.String(100))

    quiz_id = db.Column(
        db.Integer,
        db.ForeignKey('quiz.id')
    )

    score = db.Column(db.Integer)

    college_id = db.Column(
        db.Integer,
        db.ForeignKey('college.id')
    )

    branch_id = db.Column(
        db.Integer,
        db.ForeignKey('branch.id')
    )


class Notice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    message = db.Column(db.Text)
    college_id = db.Column(db.Integer)
    branch_id = db.Column(db.Integer)

class Assignment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    due_date = db.Column(db.String(50))
    file_name = db.Column(db.String(255))