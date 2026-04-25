from app import create_app
from models import db, Internship
from datetime import date

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    internships = [
        Internship(
            title="Web Development Intern",
            company="TechNova Solutions",
            location="Bangalore",
            description="Assist in developing responsive web applications using Flask and React.",
            requirements="Basic knowledge of HTML, CSS, Python, and JavaScript.",
            tech_stack="Flask, React, MySQL",
            min_cgpa=7.0,
            salary="₹10,000/month",
            duration="3 months",
            application_deadline=date(2025, 12, 31),
            contact_email="hr@technova.com"
        ),
        Internship(
            title="Data Science Intern",
            company="DataVision Labs",
            location="Pune",
            description="Work with data analytics team to analyze real-world datasets.",
            requirements="Understanding of Python, Pandas, and Machine Learning.",
            tech_stack="Python, Pandas, Scikit-learn",
            min_cgpa=7.5,
            salary="₹15,000/month",
            duration="4 months",
            application_deadline=date(2025, 11, 30),
            contact_email="careers@datavision.in"
        ),
        Internship(
            title="AI Research Intern",
            company="NeuroTech AI",
            location="Chennai",
            description="Assist in developing and training deep learning models.",
            requirements="Experience with TensorFlow or PyTorch preferred.",
            tech_stack="Python, TensorFlow, PyTorch",
            min_cgpa=8.0,
            salary="₹20,000/month",
            duration="6 months",
            application_deadline=date(2025, 12, 15),
            contact_email="interns@neurotech.ai"
        ),
        Internship(
            title="Mobile App Development Intern",
            company="Appify Solutions",
            location="Hyderabad",
            description="Build Android and iOS apps using Flutter and Firebase.",
            requirements="Basic knowledge of Flutter, Dart, and Firebase.",
            tech_stack="Flutter, Firebase, Dart",
            min_cgpa=6.5,
            salary="₹12,000/month",
            duration="3 months",
            application_deadline=date(2025, 12, 10),
            contact_email="appify.hr@gmail.com"
        ),
        Internship(
            title="Cybersecurity Intern",
            company="SecureNet Pvt Ltd",
            location="Delhi",
            description="Assist in performing penetration testing and vulnerability assessments.",
            requirements="Knowledge of networking, Linux, and basic cybersecurity concepts.",
            tech_stack="Linux, Wireshark, Burp Suite",
            min_cgpa=7.0,
            salary="₹14,000/month",
            duration="5 months",
            application_deadline=date(2025, 12, 20),
            contact_email="security@securenet.in"
        ),
        Internship(
            title="Cloud Computing Intern",
            company="CloudEdge Systems",
            location="Noida",
            description="Work on cloud infrastructure automation using AWS and Docker.",
            requirements="Understanding of AWS, Docker, and Linux.",
            tech_stack="AWS, Docker, Kubernetes",
            min_cgpa=7.2,
            salary="₹16,000/month",
            duration="4 months",
            application_deadline=date(2025, 12, 25),
            contact_email="cloudedge@career.in"
        ),
        Internship(
            title="Frontend Development Intern",
            company="PixelCraze Studios",
            location="Mumbai",
            description="Design and develop engaging web interfaces for marketing campaigns.",
            requirements="Knowledge of HTML, CSS, JavaScript, and Figma.",
            tech_stack="HTML, CSS, JavaScript, Figma",
            min_cgpa=6.8,
            salary="₹9,000/month",
            duration="3 months",
            application_deadline=date(2025, 12, 28),
            contact_email="frontend@pixelcraze.com"
        ),
        Internship(
            title="Backend Developer Intern",
            company="CodeCrafters Technologies",
            location="Coimbatore",
            description="Develop and maintain server-side APIs using Django REST Framework.",
            requirements="Experience with Python, Django, and REST APIs.",
            tech_stack="Python, Django, REST API",
            min_cgpa=7.3,
            salary="₹13,000/month",
            duration="4 months",
            application_deadline=date(2025, 12, 30),
            contact_email="backend@codecrafters.io"
        ),
        Internship(
            title="Machine Learning Intern",
            company="DeepData Analytics",
            location="Kolkata",
            description="Work on real-world ML projects involving model training and deployment.",
            requirements="Strong Python and ML fundamentals.",
            tech_stack="Python, Scikit-learn, TensorFlow",
            min_cgpa=8.2,
            salary="₹18,000/month",
            duration="6 months",
            application_deadline=date(2025, 12, 29),
            contact_email="ml@deepdata.ai"
        ),
        Internship(
            title="UI/UX Design Intern",
            company="DesignWorks Studio",
            location="Bangalore",
            description="Assist the design team in creating user-centered digital experiences.",
            requirements="Experience with Figma, Adobe XD, or Sketch.",
            tech_stack="Figma, Adobe XD, Sketch",
            min_cgpa=6.0,
            salary="₹8,000/month",
            duration="2 months",
            application_deadline=date(2025, 12, 18),
            contact_email="hr@designworks.in"
        ),
        Internship(
            title="DevOps Intern",
            company="InfraPro Systems",
            location="Chennai",
            description="Assist in CI/CD pipeline setup and infrastructure monitoring.",
            requirements="Knowledge of Jenkins, Docker, and Linux.",
            tech_stack="Docker, Jenkins, Linux",
            min_cgpa=7.5,
            salary="₹17,000/month",
            duration="5 months",
            application_deadline=date(2025, 12, 24),
            contact_email="devops@infrapro.io"
        ),
        Internship(
            title="Game Development Intern",
            company="Playverse Entertainment",
            location="Pune",
            description="Work with Unity developers to create engaging 2D and 3D games.",
            requirements="Experience with Unity and C# is preferred.",
            tech_stack="Unity, C#",
            min_cgpa=6.5,
            salary="₹11,000/month",
            duration="4 months",
            application_deadline=date(2025, 12, 22),
            contact_email="games@playverse.com"
        )
    ]

    db.session.bulk_save_objects(internships)
    db.session.commit()
    print("✅ Database seeded successfully with 12 sample internships!")
