from flask import render_template, request, redirect, url_for, flash
from models import db, User, Internship, InternshipApplication
from flask_mail import Message
from app import mail

# ✅ Initialize routes (called from app.py)
def init_routes(app):

    # ---------------------------------------------
    # HOME PAGE – Display and filter internships
    # ---------------------------------------------
    @app.route('/')
    def home():
        search = request.args.get('search', '')
        tech_stack = request.args.get('tech_stack', '')
        cgpa = request.args.get('cgpa', '')
        location = request.args.get('location', '')

        internships = Internship.query

        # filters
        if search:
            internships = internships.filter(
                Internship.title.ilike(f'%{search}%') |
                Internship.company.ilike(f'%{search}%') |
                Internship.description.ilike(f'%{search}%')
            )
        if tech_stack and tech_stack != 'All':
            internships = internships.filter(Internship.tech_stack.ilike(f'%{tech_stack}%'))
        if cgpa:
            internships = internships.filter(Internship.min_cgpa <= float(cgpa))
        if location and location != 'All':
            internships = internships.filter(Internship.location.ilike(f'%{location}%'))

        internships = internships.all()

        # get unique tech stacks & locations for dropdowns
        tech_stacks = sorted({i.tech_stack for i in Internship.query.all()})
        locations = sorted({i.location for i in Internship.query.all()})

        return render_template('home.html', internships=internships,
                               tech_stacks=tech_stacks, locations=locations)

    # ---------------------------------------------
    # POST JOB – Add new internship
    # ---------------------------------------------
    @app.route('/post', methods=['GET', 'POST'])
    def post_job():
        if request.method == 'POST':
            title = request.form['title']
            company = request.form['company']
            location = request.form['location']
            description = request.form['description']
            tech_stack = request.form['tech_stack']
            min_cgpa = request.form['min_cgpa']

            new_internship = Internship(
                title=title,
                company=company,
                location=location,
                description=description,
                tech_stack=tech_stack,
                min_cgpa=min_cgpa
            )
            db.session.add(new_internship)
            db.session.commit()

            flash('Internship posted successfully!', 'success')
            return redirect(url_for('home'))

        return render_template('post.html')

    # ---------------------------------------------
    # VIEW INTERNSHIP DETAILS
    # ---------------------------------------------
    @app.route('/internship/<int:internship_id>')
    def internship_detail(internship_id):
        internship = Internship.query.get_or_404(internship_id)
        return render_template('detail.html', internship=internship)

    # ---------------------------------------------
    # APPLY FOR INTERNSHIP
    # ---------------------------------------------
    @app.route('/apply/<int:internship_id>', methods=['GET', 'POST'])
    def apply(internship_id):
        internship = Internship.query.get_or_404(internship_id)

        if request.method == 'POST':
            applicant_name = request.form['applicant_name']
            email = request.form['email']
            cgpa = request.form.get('cgpa', None)
            resume_summary = request.form['resume_summary']
            cover_letter = request.form['cover_letter']

            application = InternshipApplication(
                internship_id=internship_id,
                applicant_name=applicant_name,
                email=email,
                cgpa=cgpa,
                resume_summary=resume_summary,
                cover_letter=cover_letter,
                status='Submitted'
            )
            db.session.add(application)
            db.session.commit()

            # ✅ Flash popup message
            flash('Application has been submitted successfully!', 'success')

            # optional email confirmation
            try:
                msg = Message(
                    subject="Internship Application Submitted",
                    recipients=[email],
                    body=f"Hi {applicant_name},\n\nYour application for {internship.title} has been submitted successfully.\n\n- Departmental Internship Board"
                )
                mail.send(msg)
            except Exception as e:
                print("Email sending failed:", e)

            return redirect(url_for('home'))

        return render_template('apply.html', internship=internship)

    # ---------------------------------------------
    # ADMIN PANEL – View all applications
    # ---------------------------------------------
    @app.route('/admin/applications')
    def admin_applications():
        applications = InternshipApplication.query.all()
        return render_template('admin_applications.html', applications=applications)

    # ---------------------------------------------
    # APPROVE / REJECT APPLICATION
    # ---------------------------------------------
    @app.route('/admin/update_status/<int:app_id>/<string:status>')
    def update_status(app_id, status):
        application = InternshipApplication.query.get_or_404(app_id)
        application.status = status
        db.session.commit()

        # send email notification
        try:
            msg = Message(
                subject=f"Your Application Status: {status}",
                recipients=[application.email],
                body=f"Hello {application.applicant_name},\n\nYour application for {application.internship.title} has been {status.lower()}.\n\nRegards,\nDepartmental Internship Board"
            )
            mail.send(msg)
        except Exception as e:
            print("Email sending failed:", e)

        flash(f'Application {status.lower()} successfully!', 'info')
        return redirect(url_for('admin_applications'))
