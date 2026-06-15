from flask import Blueprint, render_template, request, redirect

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email')
        password = request.form.get('password')

        # Temporary role testing

        if email == "student@gmail.com":
            return redirect('/student')

        elif email == "teacher@gmail.com":
            return redirect('/teacher')

        elif email == "admin@gmail.com":
            return redirect('/admin')

        elif email == "superadmin@gmail.com":
            return redirect('/superadmin')

        else:
            return "User not found"

    return render_template("login.html")