from app import db

from datetime import datetime

class User(db.model):
    _tablename_='users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password=db.Column(db.String(150), nullable=False)
    role=db.Column(db.String(50), nullable=False)  # 'patient' or 'doctor'
    created_at=db.Column(db.DateTime, default=datetime.utcnow)   

    department_id=db.Column(db.Integer, db.ForeignKey('Department.id'), nullable=True)

class Department(db.model):
    _tablename_='departments'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), unique=True, nullable=False)
    description=db.Column(db.Text, nullable=True)  
    doctors=db.relationship("User",back_populates="department")

class Appointment(db.model):
    _tablename_='appointment'
    id = db.Column(db.Integer, primary_key=True)
    date=db.Column(db.String(20))
    time=db.Column(db.String(20))
    status=db.Column(db.String(20), default='Booked')

    user_id=db.Column(db.Integer, db.ForeignKey('users.id'))
    treatment_id=db.Column(db.Integer, db.ForeignKey('treatments.id'),unique=True)

class Treatment(db.model):
    _tablename_='treatment'
    id = db.Column(db.Integer, primary_key=True)
    treat_name=db.Column(db.String(150))
    description=db.Column(db.Text)