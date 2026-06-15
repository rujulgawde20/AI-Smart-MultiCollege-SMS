from app import app
from extensions import db
from models import Branch

with app.app_context():

    branches = [

        Branch(name="IT", college_id=1),
        Branch(name="CO", college_id=1),
        Branch(name="TE", college_id=1),

        Branch(name="IT", college_id=2),
        Branch(name="ME", college_id=2),
        Branch(name="TE", college_id=2),
        Branch(name="CE", college_id=2),


    ]

    db.session.add_all(branches)
    db.session.commit()

    print("Branches Created")