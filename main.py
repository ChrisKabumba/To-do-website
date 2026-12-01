import os
from flask import Flask, request, render_template, redirect, url_for, flash, abort
from flask_login import LoginManager, login_user, logout_user, current_user, login_required
from werkzeug.security import check_password_hash
from models import db, User, Task
from flask_bootstrap import Bootstrap
from dotenv import load_dotenv
from forms import SignInForm, SignUpForm, AddTaskForm

load_dotenv()
user = User()


app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DB_URI", "sqlite:///data.db")
Bootstrap(app)
login_manager = LoginManager()
login_manager.init_app(app)
db.init_app(app)

@login_manager.user_loader
def load_user(id):
    return db.session.get(User, int(id))

@app.route('/', methods=['GET', 'POST'])
def index():
    if not current_user.is_authenticated:
        flash("Please register to use this website", "info")
        return redirect(url_for('sign_in'))

    form = AddTaskForm()

    if form.validate_on_submit():
        task = Task()
        task.user_id = current_user.id
        task.description = form.description.data
        task.due_date = form.due_date.data
        task.completed = form.completed.data

        db.session.add(task)
        db.session.commit()
        return redirect(url_for('index'))
    
    return render_template('index.html', form=form)

@app.route('/sign-in', methods=['GET', 'POST'])
def sign_in():
    form = SignInForm()
    if form.validate_on_submit():    
        user = db.session.execute(db.select(User).where(User.email == form.email.data)).scalar()

        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for('index'))
        else:
            flash("Invalid email or passowrd!", "error")
            return redirect(url_for('sign_in'))
        
    return render_template('sign_in.html', form=form)

@app.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    form = SignUpForm()

    if form.validate_on_submit():
        if db.session.execute(db.select(User).where(User.email==form.email.data)).scalar():
            flash("Email already registered! Sign In instead", "error")
            return redirect(url_for('sign_up'))
        
        user = User()
        user.email = form.email.data
        user.password = form.password.data
        user.name = form.name.data
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        login_user(user)
        return redirect(url_for('index'))

    return render_template('sign_up.html', form=form)

@app.route('/sign-out')
@login_required
def sign_out():
    logout_user()
    return redirect(url_for('sign_in'))

@app.route('/delete-task/<int:task_id>')
@login_required
def delete_task(task_id):
    task = db.get_or_404(Task, int(task_id))
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)