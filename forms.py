from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, EmailField, BooleanField, DateField
from wtforms.validators import DataRequired, Length, Email, EqualTo
from datetime import date

class SignInForm(FlaskForm):
    email = EmailField("Email address", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=4)])
    submit = SubmitField("Sign In")

class SignUpForm(FlaskForm):
    email = EmailField("Email address", validators=[DataRequired(), Email()])
    name = StringField("Name", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=4)])
    confirm_password = PasswordField("Confirm password", validators=[DataRequired(), Length(min=4), EqualTo('password')])
    submit = SubmitField("Sign Up")

class AddTaskForm(FlaskForm):
    description = StringField("To-do:", validators=[DataRequired(), Length(min=5, max=500, message="Enter a valid description")])
    completed = BooleanField("Done")
    due_date = DateField("Due on")
    submit = SubmitField("Create to-do")