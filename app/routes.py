from flask import render_template, redirect, url_for, request, session, flash

from app import app, db
from app.models import Employees

users = { }

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/contact')
def contact():
    return render_template ("contact.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/signup', methods = ['GET', 'POST'])
def signup():
    if request.method == "POST":
        username= request.form.get('username')
        email= request.form.get('email')
        password= request.form.get('password')

        if username in users:
            flash("Username already taken")
            return redirect(url_for('signup'))

        users[username] = {"email":email,"password": password}
        flash("Account created successfully")
        return redirect(url_for('login'))
    return render_template('signup.html')


@app.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == "POST":
        username= request.form.get('username')
        password = request.form.get('password')

        user = users.get(username)
        if user and user['password'] == password:
            session["username"] = username
            return redirect(url_for('dashboard'))
        else:
            flash("Login failed")
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if "username" not in session:
        flash("you must be logged in")
        return redirect(url_for('login'))

    username = session["username"]
    return render_template("dashboard.html", username = username)

@app.route('/logout')
def logout():
    session.pop("username")
    flash("You have been logged out")
    return redirect(url_for('login'))

@app.route('/add_employee', methods =['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        name = request.form.get('name')
        department = request.form.get('department')
        salary = request.form.get('salary')

        new_employee = Employees(name=name, department=department, salary=salary)
        db.session.add(new_employee)
        db.session.commit()
        return redirect(url_for('employees'))
    return render_template('dashboard.html')

@app.route('/employees')
def employees():
    employees = Employees.query.all()
    return render_template("dashboard.html", employees = employees)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    employee = Employees.query.get_or_404(id)

    if request.method == "POST":
        employee.employee_id = request.form.get('employee_id')
        employee.name = request.form.get('name')
        employee.department = request.form.get('department')
        employee.salary = int(request.form.get('salary'))

        db.session.commit()
        flash("successfully updated")
        return redirect(url_for('employees'))
    return render_template("edit_employee.html", employee = employee)


@app.route('/delete/<int:id>')
def delete_employee(id):
    employee = Employees.query.get_or_404(id)
    db.session.delete(employee)
    db.session.commit()
    return redirect(url_for('employees'))

