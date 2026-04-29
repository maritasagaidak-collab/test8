from flask import Flask, render_template, request, redirect, url_for, flash, session
import re

app = Flask(__name__)
app.secret_key = 'secret123'

companies = []


def validate_registration(login, password):
    if not login or login.strip() == "":
        return "LOGIN CANNOT BE EMPTY"
    if len(password) < 6:
        return "PASSWORD MUST BE 6 CHARACTERS OR MORE"
    if not re.search(r"[A-Za-z]", password):
        return "PASSWORD MUST CONTAIN LETTERS"
    if not re.search(r"\d", password):
        return "PASSWORD MUST CONTAIN NUMBERS"
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return "PASSWORD MUST CONTAIN SPECIAL SYMBOLS"
    return None

@app.route('/')
def index():
    if not session.get('user'):
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        login = request.form.get('login')
        password = request.form.get('password')

        # Using the refactored function
        error = validate_registration(login, password)
        if error:
            flash(error)
            return redirect(url_for('register'))

        companies.append({"login": login, "password": password})
        session['user'] = login
        flash("REGISTRATION SUCCESSFUL!")
        return redirect(url_for('index'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        login_input = request.form.get('login')
        password_input = request.form.get('password')

        for company in companies:
            if company['login'] == login_input and company['password'] == password_input:
                session['user'] = login_input
                flash("YOU ARE NOW LOGGED IN!")
                return redirect(url_for('index'))


        flash("WRONG PASSWORD OR LOGIN")

        return render_template('login.html')


    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)

    flash("Ви вийшли з системи")

    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)