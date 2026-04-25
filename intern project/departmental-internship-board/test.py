from flask import Flask
from flask_mail import Mail, Message

app = Flask(__name__)

# Mail configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'arinimugunthan6@gmail.com'  # your email
app.config['MAIL_PASSWORD'] = 'enzoedobsohglquf'         # your app password
app.config['MAIL_DEFAULT_SENDER'] = 'arinimugunthan6@gmail.com'

mail = Mail(app)

@app.route('/')
def home():
    return "Server is running! Visit /send_test_mail to send a test email."

@app.route('/send_test_mail')
def send_test_mail():
    try:
        msg = Message(
    subject="Internship Selection Notification - [Your App/Organization Name]",
    recipients=["arinimugunthan6@gmail.com"]
)
        msg.body = """\
        Dear Candidate,

        We are pleased to inform you that you have been selected for the internship opportunity through our Internship Job Recommendation platform.

        Your skills and profile have been thoroughly evaluated, and we believe you will be a valuable addition to the team. Further details regarding your onboarding and project allocation will be shared shortly.

        Congratulations once again, and welcome aboard!

         
        
        """
        mail.send(msg)
        return "✅ Test email sent successfully!"
    except Exception as e:
        return f"❌ Error occurred: {e}"

if __name__ == '__main__':
    app.run(debug=True)
