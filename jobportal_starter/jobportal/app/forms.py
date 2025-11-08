from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Email, Length

class RegisterForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    role = SelectField("Role", choices=[("jobseeker","Job Seeker"), ("employer","Employer")])
    submit = SubmitField("Create account")

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Log in")

class JobForm(FlaskForm):
    title = StringField("Job Title", validators=[DataRequired()])
    company = StringField("Company", validators=[DataRequired()])
    location = StringField("Location", validators=[DataRequired()])
    category = StringField("Category")
    salary = StringField("Salary")
    description = TextAreaField("Description", validators=[DataRequired()])
    submit = SubmitField("Save Job")

class ApplicationForm(FlaskForm):
    resume_url = StringField("Resume URL (Drive/Link)")
    cover_letter = TextAreaField("Cover Letter")
    submit = SubmitField("Apply")
