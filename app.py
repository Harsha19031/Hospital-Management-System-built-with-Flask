from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from functools import wraps
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key-here-change-in-production'

db = SQLAlchemy(app)

# ==================== MODELS ====================

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    doctors = db.relationship('Doctor', backref='department', lazy=True)

class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(15))
    specialization = db.Column(db.String(100), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey('department.id'))
    experience_years = db.Column(db.Integer)
    qualification = db.Column(db.String(200))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    appointments = db.relationship('Appointment', backref='doctor', lazy=True)
    availability = db.relationship('DoctorAvailability', backref='doctor', lazy=True)

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(15), nullable=False)
    date_of_birth = db.Column(db.Date)
    gender = db.Column(db.String(10))
    address = db.Column(db.Text)
    blood_group = db.Column(db.String(5))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    appointments = db.relationship('Appointment', backref='patient', lazy=True)

class DoctorAvailability(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    start_time = db.Column(db.String(10), nullable=False)  # Format: "09:00"
    end_time = db.Column(db.String(10), nullable=False)    # Format: "17:00"
    is_available = db.Column(db.Boolean, default=True)

class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patient.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctor.id'), nullable=False)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.String(10), nullable=False)
    status = db.Column(db.String(20), default='Booked')  # Booked, Completed, Cancelled
    reason = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    treatment = db.relationship('Treatment', backref='appointment', uselist=False, lazy=True)

class Treatment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointment.id'), nullable=False)
    diagnosis = db.Column(db.Text, nullable=False)
    prescription = db.Column(db.Text)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ==================== DECORATORS ====================

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('user_type') != 'admin':
            flash('Admin access required', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def doctor_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('user_type') != 'doctor':
            flash('Doctor access required', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def patient_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('user_type') != 'patient':
            flash('Patient access required', 'danger')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== ROUTES ====================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user_type = request.form.get('user_type')
        
        if user_type == 'admin':
            admin = Admin.query.filter_by(email=email).first()
            if admin and check_password_hash(admin.password, password):
                session['user_id'] = admin.id
                session['user_type'] = 'admin'
                session['username'] = admin.username
                flash('Welcome Admin!', 'success')
                return redirect(url_for('admin_dashboard'))
        
        elif user_type == 'doctor':
            doctor = Doctor.query.filter_by(email=email, is_active=True).first()
            if doctor and check_password_hash(doctor.password, password):
                session['user_id'] = doctor.id
                session['user_type'] = 'doctor'
                session['username'] = doctor.name
                flash(f'Welcome Dr. {doctor.name}!', 'success')
                return redirect(url_for('doctor_dashboard'))
        
        elif user_type == 'patient':
            patient = Patient.query.filter_by(email=email, is_active=True).first()
            if patient and check_password_hash(patient.password, password):
                session['user_id'] = patient.id
                session['user_type'] = 'patient'
                session['username'] = patient.name
                flash(f'Welcome {patient.name}!', 'success')
                return redirect(url_for('patient_dashboard'))
        
        flash('Invalid credentials', 'danger')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        phone = request.form.get('phone')
        dob = request.form.get('date_of_birth')
        gender = request.form.get('gender')
        address = request.form.get('address')
        blood_group = request.form.get('blood_group')
        
        # Check if email already exists
        if Patient.query.filter_by(email=email).first():
            flash('Email already registered', 'danger')
            return redirect(url_for('register'))
        
        # Create new patient
        new_patient = Patient(
            name=name,
            email=email,
            password=generate_password_hash(password),
            phone=phone,
            date_of_birth=datetime.strptime(dob, '%Y-%m-%d').date() if dob else None,
            gender=gender,
            address=address,
            blood_group=blood_group
        )
        
        db.session.add(new_patient)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))

# ==================== ADMIN ROUTES ====================

@app.route('/admin/dashboard')
@login_required
@admin_required
def admin_dashboard():
    total_doctors = Doctor.query.filter_by(is_active=True).count()
    total_patients = Patient.query.filter_by(is_active=True).count()
    total_appointments = Appointment.query.count()
    upcoming_appointments = Appointment.query.filter(
        Appointment.appointment_date >= datetime.now().date(),
        Appointment.status == 'Booked'
    ).count()
    
    recent_appointments = Appointment.query.order_by(
        Appointment.created_at.desc()
    ).limit(10).all()
    
    return render_template('admin/dashboard.html',
                         total_doctors=total_doctors,
                         total_patients=total_patients,
                         total_appointments=total_appointments,
                         upcoming_appointments=upcoming_appointments,
                         recent_appointments=recent_appointments)

@app.route('/admin/doctors')
@login_required
@admin_required
def admin_doctors():
    search = request.args.get('search', '')
    if search:
        doctors = Doctor.query.filter(
            (Doctor.name.contains(search)) | 
            (Doctor.specialization.contains(search))
        ).all()
    else:
        doctors = Doctor.query.all()
    
    departments = Department.query.all()
    return render_template('admin/doctors.html', doctors=doctors, departments=departments)

@app.route('/admin/doctor/add', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_add_doctor():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        phone = request.form.get('phone')
        specialization = request.form.get('specialization')
        department_id = request.form.get('department_id')
        experience = request.form.get('experience_years')
        qualification = request.form.get('qualification')
        
        if Doctor.query.filter_by(email=email).first():
            flash('Email already exists', 'danger')
            return redirect(url_for('admin_add_doctor'))
        
        new_doctor = Doctor(
            name=name,
            email=email,
            password=generate_password_hash(password),
            phone=phone,
            specialization=specialization,
            department_id=department_id if department_id else None,
            experience_years=experience,
            qualification=qualification
        )
        
        db.session.add(new_doctor)
        db.session.commit()
        
        flash('Doctor added successfully', 'success')
        return redirect(url_for('admin_doctors'))
    
    departments = Department.query.all()
    return render_template('admin/add_doctor.html', departments=departments)

@app.route('/admin/doctor/edit/<int:id>', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_edit_doctor(id):
    doctor = Doctor.query.get_or_404(id)
    
    if request.method == 'POST':
        doctor.name = request.form.get('name')
        doctor.phone = request.form.get('phone')
        doctor.specialization = request.form.get('specialization')
        doctor.department_id = request.form.get('department_id')
        doctor.experience_years = request.form.get('experience_years')
        doctor.qualification = request.form.get('qualification')
        
        db.session.commit()
        flash('Doctor updated successfully', 'success')
        return redirect(url_for('admin_doctors'))
    
    departments = Department.query.all()
    return render_template('admin/edit_doctor.html', doctor=doctor, departments=departments)

@app.route('/admin/doctor/delete/<int:id>')
@login_required
@admin_required
def admin_delete_doctor(id):
    doctor = Doctor.query.get_or_404(id)
    doctor.is_active = False
    db.session.commit()
    flash('Doctor removed successfully', 'success')
    return redirect(url_for('admin_doctors'))

@app.route('/admin/patients')
@login_required
@admin_required
def admin_patients():
    search = request.args.get('search', '')
    if search:
        patients = Patient.query.filter(
            (Patient.name.contains(search)) | 
            (Patient.email.contains(search)) |
            (Patient.phone.contains(search))
        ).all()
    else:
        patients = Patient.query.all()
    
    return render_template('admin/patients.html', patients=patients)

@app.route('/admin/appointments')
@login_required
@admin_required
def admin_appointments():
    appointments = Appointment.query.order_by(
        Appointment.appointment_date.desc(),
        Appointment.appointment_time.desc()
    ).all()
    return render_template('admin/appointments.html', appointments=appointments)

# ==================== DOCTOR ROUTES ====================

@app.route('/doctor/dashboard')
@login_required
@doctor_required
def doctor_dashboard():
    doctor_id = session['user_id']
    
    today = datetime.now().date()
    next_week = today + timedelta(days=7)
    
    upcoming_appointments = Appointment.query.filter(
        Appointment.doctor_id == doctor_id,
        Appointment.appointment_date >= today,
        Appointment.appointment_date <= next_week,
        Appointment.status == 'Booked'
    ).order_by(Appointment.appointment_date, Appointment.appointment_time).all()
    
    total_patients = db.session.query(Appointment.patient_id).filter(
        Appointment.doctor_id == doctor_id
    ).distinct().count()
    
    completed_today = Appointment.query.filter(
        Appointment.doctor_id == doctor_id,
        Appointment.appointment_date == today,
        Appointment.status == 'Completed'
    ).count()
    
    return render_template('doctor/dashboard.html',
                         upcoming_appointments=upcoming_appointments,
                         total_patients=total_patients,
                         completed_today=completed_today)

@app.route('/doctor/appointments')
@login_required
@doctor_required
def doctor_appointments():
    doctor_id = session['user_id']
    appointments = Appointment.query.filter_by(doctor_id=doctor_id).order_by(
        Appointment.appointment_date.desc()
    ).all()
    return render_template('doctor/appointments.html', appointments=appointments)

@app.route('/doctor/appointment/<int:id>/complete', methods=['GET', 'POST'])
@login_required
@doctor_required
def doctor_complete_appointment(id):
    appointment = Appointment.query.get_or_404(id)
    
    if appointment.doctor_id != session['user_id']:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('doctor_dashboard'))
    
    if request.method == 'POST':
        diagnosis = request.form.get('diagnosis')
        prescription = request.form.get('prescription')
        notes = request.form.get('notes')
        
        appointment.status = 'Completed'
        
        treatment = Treatment(
            appointment_id=appointment.id,
            diagnosis=diagnosis,
            prescription=prescription,
            notes=notes
        )
        
        db.session.add(treatment)
        db.session.commit()
        
        flash('Appointment completed successfully', 'success')
        return redirect(url_for('doctor_appointments'))
    
    return render_template('doctor/complete_appointment.html', appointment=appointment)

@app.route('/doctor/patient/<int:id>/history')
@login_required
@doctor_required
def doctor_patient_history(id):
    patient = Patient.query.get_or_404(id)
    appointments = Appointment.query.filter_by(
        patient_id=id,
        status='Completed'
    ).order_by(Appointment.appointment_date.desc()).all()
    
    return render_template('doctor/patient_history.html', 
                         patient=patient, 
                         appointments=appointments)

@app.route('/doctor/availability', methods=['GET', 'POST'])
@login_required
@doctor_required
def doctor_availability():
    doctor_id = session['user_id']
    
    if request.method == 'POST':
        # Delete existing availability for next 7 days
        today = datetime.now().date()
        DoctorAvailability.query.filter(
            DoctorAvailability.doctor_id == doctor_id,
            DoctorAvailability.date >= today
        ).delete()
        
        # Add new availability
        for i in range(7):
            date = today + timedelta(days=i)
            is_available = request.form.get(f'available_{i}') == 'on'
            
            if is_available:
                start_time = request.form.get(f'start_time_{i}')
                end_time = request.form.get(f'end_time_{i}')
                
                availability = DoctorAvailability(
                    doctor_id=doctor_id,
                    date=date,
                    start_time=start_time,
                    end_time=end_time,
                    is_available=True
                )
                db.session.add(availability)
        
        db.session.commit()
        flash('Availability updated successfully', 'success')
        return redirect(url_for('doctor_dashboard'))
    
    # Get existing availability
    today = datetime.now().date()
    availability = DoctorAvailability.query.filter(
        DoctorAvailability.doctor_id == doctor_id,
        DoctorAvailability.date >= today
    ).all()
    
    availability_dict = {av.date: av for av in availability}
    
    dates = [(today + timedelta(days=i)) for i in range(7)]
    
    return render_template('doctor/availability.html', 
                         dates=dates, 
                         availability_dict=availability_dict)

# ==================== PATIENT ROUTES ====================

@app.route('/patient/dashboard')
@login_required
@patient_required
def patient_dashboard():
    patient_id = session['user_id']
    
    departments = Department.query.all()
    
    today = datetime.now().date()
    upcoming_appointments = Appointment.query.filter(
        Appointment.patient_id == patient_id,
        Appointment.appointment_date >= today,
        Appointment.status == 'Booked'
    ).order_by(Appointment.appointment_date, Appointment.appointment_time).all()
    
    # Get doctors with availability for next 7 days
    next_week = today + timedelta(days=7)
    available_doctors = db.session.query(Doctor).join(DoctorAvailability).filter(
        DoctorAvailability.date >= today,
        DoctorAvailability.date <= next_week,
        DoctorAvailability.is_available == True,
        Doctor.is_active == True
    ).distinct().all()
    
    return render_template('patient/dashboard.html',
                         departments=departments,
                         upcoming_appointments=upcoming_appointments,
                         available_doctors=available_doctors)

@app.route('/patient/doctors')
@login_required
@patient_required
def patient_doctors():
    search = request.args.get('search', '')
    specialization = request.args.get('specialization', '')
    
    query = Doctor.query.filter_by(is_active=True)
    
    if search:
        query = query.filter(Doctor.name.contains(search))
    
    if specialization:
        query = query.filter(Doctor.specialization.contains(specialization))
    
    doctors = query.all()
    departments = Department.query.all()
    
    return render_template('patient/doctors.html', 
                         doctors=doctors, 
                         departments=departments)

@app.route('/patient/book/<int:doctor_id>', methods=['GET', 'POST'])
@login_required
@patient_required
def patient_book_appointment(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    patient_id = session['user_id']
    
    if request.method == 'POST':
        appointment_date = datetime.strptime(request.form.get('appointment_date'), '%Y-%m-%d').date()
        appointment_time = request.form.get('appointment_time')
        reason = request.form.get('reason')
        
        # Check for conflicting appointments
        existing = Appointment.query.filter_by(
            doctor_id=doctor_id,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            status='Booked'
        ).first()
        
        if existing:
            flash('This time slot is already booked', 'danger')
            return redirect(url_for('patient_book_appointment', doctor_id=doctor_id))
        
        new_appointment = Appointment(
            patient_id=patient_id,
            doctor_id=doctor_id,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
            reason=reason,
            status='Booked'
        )
        
        db.session.add(new_appointment)
        db.session.commit()
        
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('patient_appointments'))
    
    # Get doctor's availability for next 7 days
    today = datetime.now().date()
    availability = DoctorAvailability.query.filter(
        DoctorAvailability.doctor_id == doctor_id,
        DoctorAvailability.date >= today,
        DoctorAvailability.is_available == True
    ).order_by(DoctorAvailability.date).all()
    
    return render_template('patient/book_appointment.html', 
                         doctor=doctor, 
                         availability=availability)

@app.route('/patient/appointments')
@login_required
@patient_required
def patient_appointments():
    patient_id = session['user_id']
    appointments = Appointment.query.filter_by(patient_id=patient_id).order_by(
        Appointment.appointment_date.desc()
    ).all()
    return render_template('patient/appointments.html', appointments=appointments)

@app.route('/patient/appointment/<int:id>/cancel')
@login_required
@patient_required
def patient_cancel_appointment(id):
    appointment = Appointment.query.get_or_404(id)
    
    if appointment.patient_id != session['user_id']:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('patient_dashboard'))
    
    appointment.status = 'Cancelled'
    db.session.commit()
    
    flash('Appointment cancelled successfully', 'success')
    return redirect(url_for('patient_appointments'))

@app.route('/patient/history')
@login_required
@patient_required
def patient_history():
    patient_id = session['user_id']
    appointments = Appointment.query.filter_by(
        patient_id=patient_id,
        status='Completed'
    ).order_by(Appointment.appointment_date.desc()).all()
    
    return render_template('patient/history.html', appointments=appointments)

@app.route('/patient/profile', methods=['GET', 'POST'])
@login_required
@patient_required
def patient_profile():
    patient = Patient.query.get(session['user_id'])
    
    if request.method == 'POST':
        patient.name = request.form.get('name')
        patient.phone = request.form.get('phone')
        patient.address = request.form.get('address')
        patient.blood_group = request.form.get('blood_group')
        
        db.session.commit()
        flash('Profile updated successfully', 'success')
        return redirect(url_for('patient_profile'))
    
    return render_template('patient/profile.html', patient=patient)

# ==================== INITIALIZATION ====================

def init_db():
    """Initialize database with tables and default admin"""
    with app.app_context():
        db.create_all()
        
        # Create default admin if not exists
        if not Admin.query.filter_by(username='admin').first():
            admin = Admin(
                username='admin',
                email='admin@hospital.com',
                password=generate_password_hash('admin123')
            )
            db.session.add(admin)
        
        # Create some default departments
        if Department.query.count() == 0:
            departments = [
                Department(name='Cardiology', description='Heart and cardiovascular system'),
                Department(name='Orthopedics', description='Bones and muscles'),
                Department(name='Pediatrics', description='Children healthcare'),
                Department(name='Dermatology', description='Skin conditions'),
                Department(name='Neurology', description='Brain and nervous system'),
                Department(name='General Medicine', description='General health issues')
            ]
            db.session.add_all(departments)
        
        db.session.commit()
        print("Database initialized successfully!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True)