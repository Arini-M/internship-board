# models.py
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# -----------------------------
# User Model
# -----------------------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    email = db.Column(db.String(120), nullable=False, unique=True)
    full_name = db.Column(db.String(150))
    role = db.Column(db.String(50), nullable=False)  # 'student' or 'admin'
    cgpa = db.Column(db.Float)
    password = db.Column(db.String(255), nullable=False)

    applications = db.relationship('InternshipApplication', backref='applicant', lazy=True)

# -----------------------------
# Internship Model
# -----------------------------
class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    company = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    tech_stack = db.Column(db.String(255))
    location = db.Column(db.String(100))
    cgpa_requirement = db.Column(db.Float)
    posted_date = db.Column(db.DateTime, default=datetime.utcnow)

    applications = db.relationship('InternshipApplication', backref='internship', lazy=True)

# -----------------------------
# Internship Application Model
# -----------------------------
class InternshipApplication(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    internship_id = db.Column(db.Integer, db.ForeignKey('internship.id'), nullable=False)
    resume_summary = db.Column(db.Text, nullable=False)
    cover_letter = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(50), default='Submitted')
    applied_on = db.Column(db.DateTime, default=datetime.utcnow)
