from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from app import db  

class Internship(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    company = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    requirements = db.Column(db.Text, nullable=False)
    tech_stack = db.Column(db.String(500), nullable=False)
    min_cgpa = db.Column(db.Float, nullable=False, default=0.0)
    salary = db.Column(db.String(100), nullable=False)
    duration = db.Column(db.String(100), nullable=False)
    application_deadline = db.Column(db.Date, nullable=False)
    contact_email = db.Column(db.String(200), nullable=False)
    posted_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    applications = db.relationship('Application', backref='internship', lazy=True, cascade='all, delete-orphan')


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    internship_id = db.Column(db.Integer, db.ForeignKey('internship.id'), nullable=False)
    applicant_name = db.Column(db.String(200), nullable=False)
    applicant_email = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    cgpa = db.Column(db.Float, nullable=False)
    resume_text = db.Column(db.Text, nullable=False)
    cover_letter = db.Column(db.Text, nullable=False)
    skills = db.Column(db.String(500), nullable=False)
    applied_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50), default='pending')
