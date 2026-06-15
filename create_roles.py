from app import app
from extensions import db, bcrypt
from models import User

with app.app_context():

    teacher = User(
        name="Teacher One",
        email="teacher@gmail.com",
        password=bcrypt.generate_password_hash("1234").decode('utf-8'),
        role="teacher",
        college_id=1,
        branch_id=1
    )

    admin = User(
        name="Admin One",
        email="admin@gmail.com",
        password=bcrypt.generate_password_hash("1234").decode('utf-8'),
        role="admin",
        college_id=1,
        branch_id=1
    )

    superadmin = User(
        name="Super Admin",
        email="superadmin@gmail.com",
        password=bcrypt.generate_password_hash("1234").decode('utf-8'),
        role="superadmin",
        college_id=1,
        branch_id=1
    )

    db.session.add(teacher)
    db.session.add(admin)
    db.session.add(superadmin)

    db.session.commit()

    print("Teacher, Admin and Super Admin Created Successfully")