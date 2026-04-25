#!/usr/bin/env python3
"""
Script to add sample internship data to the database
"""
from app import app, db
from models import Internship
from datetime import datetime, date

def add_sample_data():
    with app.app_context():
        # Clear existing data
        Internship.query.delete()
        
        # Sample internship data matching the UI style
        sample_internships = [
            {
                'title': 'Frontend Developer Intern',
                'company': 'Innovate Inc.',
                'location': 'Mumbai, India',
                'description': 'Join our team to build beautiful and responsive user interfaces for our next-generation products. You will work closely with our design and product teams.',
                'requirements': 'Strong foundation in HTML, CSS, and JavaScript. Experience with modern frontend frameworks preferred.',
                'tech_stack': 'React, TypeScript, Tailwind CSS, Git',
                'min_cgpa': 8.0,
                'salary': '₹25,000/month',
                'duration': '3 months',
                'application_deadline': date(2025, 8, 15),
                'contact_email': 'hr@innovateinc.com'
            },
            {
                'title': 'Backend Developer Intern',
                'company': 'DataStream Corp.',
                'location': 'Bangalore, India',
                'description': 'We are looking for a backend intern to help us build and maintain our data processing pipelines. Experience with cloud services is a plus.',
                'requirements': 'Knowledge of server-side programming and database management. Understanding of API development.',
                'tech_stack': 'Node.js, Express, PostgreSQL, Docker, AWS',
                'min_cgpa': 8.5,
                'salary': '₹30,000/month',
                'duration': '6 months',
                'application_deadline': date(2025, 8, 20),
                'contact_email': 'careers@datastream.com'
            },
            {
                'title': 'Full Stack Developer Intern',
                'company': 'TechSolutions Ltd.',
                'location': 'Pune, India',
                'description': 'Work on both frontend and backend development for our web applications. Great opportunity to learn full-stack development.',
                'requirements': 'Basic understanding of web development concepts. Willingness to learn new technologies.',
                'tech_stack': 'Python, Django, React, MySQL, Git',
                'min_cgpa': 7.5,
                'salary': '₹22,000/month',
                'duration': '4 months',
                'application_deadline': date(2025, 8, 25),
                'contact_email': 'internships@techsolutions.com'
            },
            {
                'title': 'Mobile App Developer Intern',
                'company': 'AppCraft Studios',
                'location': 'Hyderabad, India',
                'description': 'Develop mobile applications for iOS and Android platforms. Work with cross-platform development tools.',
                'requirements': 'Knowledge of mobile development concepts. Experience with React Native or Flutter preferred.',
                'tech_stack': 'React Native, Flutter, JavaScript, Firebase',
                'min_cgpa': 7.0,
                'salary': '₹20,000/month',
                'duration': '3 months',
                'application_deadline': date(2025, 8, 30),
                'contact_email': 'mobile@appcraft.com'
            },
            {
                'title': 'Data Science Intern',
                'company': 'Analytics Pro',
                'location': 'Delhi, India',
                'description': 'Analyze large datasets and build machine learning models. Work with our data science team on real-world projects.',
                'requirements': 'Strong mathematical background. Knowledge of statistics and machine learning concepts.',
                'tech_stack': 'Python, Pandas, NumPy, Scikit-learn, TensorFlow',
                'min_cgpa': 8.0,
                'salary': '₹28,000/month',
                'duration': '5 months',
                'application_deadline': date(2025, 9, 5),
                'contact_email': 'data@analyticspro.com'
            },
            {
                'title': 'DevOps Intern',
                'company': 'CloudTech Systems',
                'location': 'Chennai, India',
                'description': 'Learn about deployment, monitoring, and infrastructure management. Work with containerization and CI/CD pipelines.',
                'requirements': 'Basic understanding of Linux systems. Interest in automation and infrastructure.',
                'tech_stack': 'Docker, Kubernetes, Jenkins, AWS, Terraform',
                'min_cgpa': 7.5,
                'salary': '₹26,000/month',
                'duration': '4 months',
                'application_deadline': date(2025, 9, 10),
                'contact_email': 'devops@cloudtech.com'
            },
            {
                'title': 'UI/UX Design Intern',
                'company': 'Creative Minds',
                'location': 'Mumbai, India',
                'description': 'Create user-centered designs for web and mobile applications. Work with design systems and prototyping tools.',
                'requirements': 'Portfolio showcasing design work. Knowledge of design principles and user experience.',
                'tech_stack': 'Figma, Adobe XD, Sketch, Principle, InVision',
                'min_cgpa': 7.0,
                'salary': '₹18,000/month',
                'duration': '3 months',
                'application_deadline': date(2025, 9, 15),
                'contact_email': 'design@creativeminds.com'
            },
            {
                'title': 'Cybersecurity Intern',
                'company': 'SecureNet Solutions',
                'location': 'Bangalore, India',
                'description': 'Learn about network security, vulnerability assessment, and incident response. Work with security tools and frameworks.',
                'requirements': 'Interest in cybersecurity. Basic networking knowledge preferred.',
                'tech_stack': 'Wireshark, Nmap, Metasploit, Burp Suite, Python',
                'min_cgpa': 8.0,
                'salary': '₹24,000/month',
                'duration': '6 months',
                'application_deadline': date(2025, 9, 20),
                'contact_email': 'security@securenet.com'
            }
        ]
        
        # Add sample internships to database
        for internship_data in sample_internships:
            internship = Internship(**internship_data)
            db.session.add(internship)
        
        db.session.commit()
        print(f"Added {len(sample_internships)} sample internships to the database")

if __name__ == '__main__':
    add_sample_data()