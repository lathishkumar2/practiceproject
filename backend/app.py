from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_mail import Mail, Message

app = Flask(__name__)
CORS(app)

# EMAIL CONFIG
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'lathishk788@gmail.com'
app.config['MAIL_PASSWORD'] = 'fsyd rqnd onll aoac'

mail = Mail(app)

@app.route('/')
def home():
    return "Backend Running"

@app.route('/contact', methods=['POST'])
def contact():

    data = request.json

    name = data.get('name')
    phone = data.get('phone')
    message = data.get('message')

    # EMAIL SEND
    msg = Message(
        subject="New Customer Request",
        sender='lathishk788@gmail.com',
        recipients=['lathishk788@gmail.com']
    )

    msg.body = f"""
    New Contact Form Submitted

    Name: {name}
    Phone: {phone}
    Message: {message}
    """

    mail.send(msg)

    return jsonify({
        "message": "Message Sent Successfully"
    })

app.run(debug=True)