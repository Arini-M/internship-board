from flask import render_template, request, redirect, url_for, flash, jsonify
from flask_mail import Message
from models import Internship, Application
from datetime import datetime

def init_routes(app, db, mail):

    @app.route('/')
    def index():
        search_query = request.args.get('search', '')
        tech_filter = request.args.get('tech', '')
        cgpa_filter = request.args.get('cgpa', '')
        location_filter = request.args.get('location', '')

        query = Internship.query.filter_by(is_active=True)

        if search_query:
            query = query.filter(
                (Internship.title.contains(search_query)) |
                (Internship.company.contains(search_query)) |
                (Internship.description.contains(search_query))
            )

        if tech_filter:
            query = query.filter(Internship.tech_stack.contains(tech_filter))

        if cgpa_filter:
            try:
                cgpa_value = float(cgpa_filter)
                query = query.filter(Internship.min_cgpa <= cgpa_value)
            except:
                pass

        if location_filter:
            query = query.filter(Internship.location.contains(location_filter))

        internships = query.order_by(Internship.posted_date.desc()).all()

        all_internships = Internship.query.filter_by(is_active=True).all()
        tech_stacks = set()
        locations = set()

        for internship in all_internships:
            tech_stacks.update([t.strip() for t in internship.tech_stack.split(',')])
            locations.add(internship.location)

        return render_template('index.html',
                               internships=internships,
                               tech_stacks=sorted(tech_stacks),
                               locations=sorted(locations),
                               search_query=search_query,
                               tech_filter=tech_filter,
                               cgpa_filter=cgpa_filter,
                               location_filter=location_filter)

    # ---------------------------
    # FIXED: POST_JOB ROUTE ADDED
    # ---------------------------
    @app.route('/post_job', methods=['GET', 'POST'])
    def post_job():
        if request.method == 'POST':
            try:
                title = request.form.get('title')
                company = request.form.get('company')
                location = request.form.get('location')
                description = request.form.get('description')
                requirements = request.form.get('requirements')
                tech_stack = request.form.get('tech_stack')
                min_cgpa = float(request.form.get('min_cgpa', 0))
                salary = request.form.get('salary')
                duration = request.form.get('duration')
                application_deadline = datetime.strptime(
                    request.form.get('application_deadline'),
                    '%Y-%m-%d'
                ).date()
                contact_email = request.form.get('contact_email')

                internship = Internship(
                    title=title,
                    company=company,
                    location=location,
                    description=description,
                    requirements=requirements,
                    tech_stack=tech_stack,
                    min_cgpa=min_cgpa,
                    salary=salary,
                    duration=duration,
                    application_deadline=application_deadline,
                    contact_email=contact_email
                )

                db.session.add(internship)
                db.session.commit()

                flash('Internship posted successfully!', 'success')
                return redirect(url_for('index'))

            except Exception as e:
                db.session.rollback()
                flash(f"Error posting job: {e}", "error")

        return render_template("post_job.html")

    # ---------------------------
    # TEST MAIL ROUTE
    # ---------------------------
    @app.route('/test_mail')
    def test_mail():
        try:
            msg = Message(
                subject="Test Email",
                recipients=["yourmail@gmail.com"],
                body="Mail OK!"
            )
            mail.send(msg)
            return "Test mail sent!"
        except Exception as e:
            return f"Error: {e}"

    # ---------------------------
    # APPLY ROUTE (APPLICANT EMAIL ONLY)
    # ---------------------------
    @app.route('/apply/<int:job_id>', methods=['GET', 'POST'])
    def apply(job_id):
        internship = Internship.query.get_or_404(job_id)

        if request.method == 'POST':
            try:
                applicant_name = request.form.get('applicant_name')
                applicant_email = request.form.get('applicant_email')
                phone = request.form.get('phone')
                cgpa = float(request.form.get('cgpa'))
                resume_text = request.form.get('resume_text')
                cover_letter = request.form.get('cover_letter')
                skills = request.form.get('skills')

                application = Application(
                    internship_id=job_id,
                    applicant_name=applicant_name,
                    applicant_email=applicant_email,
                    phone=phone,
                    cgpa=cgpa,
                    resume_text=resume_text,
                    cover_letter=cover_letter,
                    skills=skills
                )

                db.session.add(application)
                db.session.commit()
                print("DEBUG EMAIL SENDER:", app.config['MAIL_USERNAME'])
                print("DEBUG EMAIL PASS:", app.config['MAIL_PASSWORD'])
                print("DEBUG EMAIL TO:", applicant_email)
                # ---------------------------
                # SEND MAIL TO APPLICANT ONLY
                # ---------------------------
                try:
                    msg = Message(
                        subject=f"Application Received - {internship.title}",
                        recipients=[applicant_email],
                        body=f"""Hello {applicant_name},

Thank you for applying for {internship.title} at {internship.company}.

Your application has been received successfully.

Your Details:
Name: {applicant_name}
Email: {applicant_email}
Phone: {phone}
CGPA: {cgpa}
Skills: {skills}

We will contact you soon.

Thank you,
Internship Portal Team
"""
                    )
                    mail.send(msg)

                except Exception as e:
                    print("Mail error:", e)
                    flash("Application saved but email failed.", "warning")

                flash("Application submitted successfully!", "success")
                return redirect(url_for("job_detail", job_id=job_id))

            except Exception as e:
                db.session.rollback()
                flash(f"Error: {e}", "error")

        return render_template("apply.html", internship=internship)

    # ---------------------------
    # JOB DETAIL
    # ---------------------------
    @app.route('/job/<int:job_id>')
    def job_detail(job_id):
        internship = Internship.query.get_or_404(job_id)
        return render_template("job_detail.html", internship=internship)

    # ---------------------------
    # APPLICATION LIST (Recruiter)
    # ---------------------------
    @app.route('/applications/<int:job_id>')
    def applications(job_id):
        internship = Internship.query.get_or_404(job_id)
        applications = Application.query.filter_by(internship_id=job_id).all()
        return render_template("applications.html", internship=internship, applications=applications)

    @app.route('/update_application_status/<int:application_id>', methods=['POST'])
    def update_application_status(application_id):
        application = Application.query.get_or_404(application_id)
        new_status = request.form.get('status')
        application.status = new_status
        db.session.commit()
        return redirect(url_for('applications', job_id=application.internship_id))
