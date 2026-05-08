from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
CORS(app)

# DATABASE CONFIG
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///customers.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# DATABASE TABLE
class Customer(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    phone = db.Column(db.String(20))

    message = db.Column(db.Text)

# CREATE DATABASE
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return "Backend Running"

# SAVE FORM DATA
@app.route('/contact', methods=['POST'])
def contact():

    data = request.json

    name = data.get('name')
    phone = data.get('phone')
    message = data.get('message')

    # SAVE TO DATABASE
    new_customer = Customer(
        name=name,
        phone=phone,
        message=message
    )

    db.session.add(new_customer)
    db.session.commit()

    return jsonify({
        "message": "Customer Saved Successfully"
    })

app.run(debug=True)