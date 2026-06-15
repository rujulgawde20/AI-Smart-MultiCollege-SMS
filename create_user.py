from app import app
from extensions import db, bcrypt
from models import User

with app.app_context():

    hashed_password = bcrypt.generate_password_hash("1234").decode('utf-8')

    student = User(
        name="Rujul",
        email="student@gmail.com",
        password=hashed_password,
        role="student",
        college_id=1,
        branch_id=1
    )

    db.session.add(student)
    db.session.commit()

    print("Student Created Successfully")