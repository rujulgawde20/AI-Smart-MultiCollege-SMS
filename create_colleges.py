from app import app
from extensions import db
from models import College

with app.app_context():

    college1 = College(name="Vidyalankar Polytechnic")
    college2 = College(name="Government Polytechnic ")

    db.session.add(college1)
    db.session.add(college2)

    db.session.commit()

    print("Colleges Created")