"""
Script to create all patient template files
Run this to complete all patient-related templates
"""

import os

templates = {
    'doctor/dashboard.html': '''{% extends "base.html" %}

{% block title %}Doctor Dashboard{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('doctor_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('doctor_appointments') }}">
                    <i class="fas fa-calendar"></i> Appointments
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('doctor_availability') }}">
                    <i class="fas fa-clock"></i> My Availability
                </a>
            </li>
        </ul>
    </div>
</nav>
{% endblock %}

{% block content %}
<h2 class="mb-4">Doctor Dashboard</h2>

<div class="row mb-4">
    <div class="col-md-4">
        <div class="card stat-card bg-info text-white">
            <div class="card-body">
                <h5>Today's Completed</h5>
                <h2>{{ completed_today }}</h2>
            </div>
        </div>
    </div>
    <div class="col-md-4">
        <div class="card stat-card bg-success text-white">
            <div class="card-body">
                <h5>Total Patients</h5>
                <h2>{{ total_patients }}</h2>
            </div>
        </div>
    </div>
    <div class="col-md-4">
        <div class="card stat-card bg-warning text-white">
            <div class="card-body">
                <h5>Upcoming This Week</h5>
                <h2>{{ upcoming_appointments|length }}</h2>
            </div>
        </div>
    </div>
</div>

<div class="card">
    <div class="card-header">
        <h5 class="mb-0">Upcoming Appointments</h5>
    </div>
    <div class="card-body">
        {% if upcoming_appointments %}
        <div class="table-responsive">
            <table class="table table-hover">
                <thead>
                    <tr>
                        <th>Patient</th>
                        <th>Date</th>
                        <th>Time</th>
                        <th>Reason</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {% for apt in upcoming_appointments %}
                    <tr>
                        <td>{{ apt.patient.name }}</td>
                        <td>{{ apt.appointment_date }}</td>
                        <td>{{ apt.appointment_time }}</td>
                        <td>{{ apt.reason or 'General checkup' }}</td>
                        <td>
                            <a href="{{ url_for('doctor_complete_appointment', id=apt.id) }}" class="btn btn-sm btn-success">Complete</a>
                            <a href="{{ url_for('doctor_patient_history', id=apt.patient_id) }}" class="btn btn-sm btn-info">History</a>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% else %}
        <p class="text-muted">No upcoming appointments</p>
        {% endif %}
    </div>
</div>
{% endblock %}''',

    'patient/dashboard.html': '''{% extends "base.html" %}

{% block title %}Patient Dashboard{% endblock %}

{% block content %}
<div class="container-fluid">
    <h2 class="mb-4">Welcome, {{ session.username }}!</h2>
    
    <div class="row mb-4">
        <div class="col-md-12">
            <div class="card">
                <div class="card-header bg-primary text-white">
                    <h5 class="mb-0">Available Departments/Specializations</h5>
                </div>
                <div class="card-body">
                    <div class="row">
                        {% for dept in departments %}
                        <div class="col-md-4 mb-3">
                            <div class="card h-100">
                                <div class="card-body">
                                    <h5 class="card-title">{{ dept.name }}</h5>
                                    <p class="card-text">{{ dept.description }}</p>
                                    <a href="{{ url_for('patient_doctors', specialization=dept.name) }}" class="btn btn-sm btn-primary">View Doctors</a>
                                </div>
                            </div>
                        </div>
                        {% endfor %}
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <div class="row">
        <div class="col-md-6">
            <div class="card">
                <div class="card-header bg-success text-white">
                    <h5 class="mb-0">My Upcoming Appointments</h5>
                </div>
                <div class="card-body">
                    {% if upcoming_appointments %}
                    <div class="list-group">
                        {% for apt in upcoming_appointments %}
                        <div class="list-group-item">
                            <div class="d-flex justify-content-between align-items-center">
                                <div>
                                    <h6 class="mb-1">Dr. {{ apt.doctor.name }}</h6>
                                    <p class="mb-1">{{ apt.doctor.specialization }}</p>
                                    <small>{{ apt.appointment_date }} at {{ apt.appointment_time }}</small>
                                </div>
                                <a href="{{ url_for('patient_cancel_appointment', id=apt.id) }}" class="btn btn-sm btn-danger" onclick="return confirm('Cancel this appointment?')">Cancel</a>
                            </div>
                        </div>
                        {% endfor %}
                    </div>
                    {% else %}
                    <p class="text-muted">No upcoming appointments</p>
                    {% endif %}
                    <div class="mt-3">
                        <a href="{{ url_for('patient_appointments') }}" class="btn btn-primary">View All Appointments</a>
                    </div>
                </div>
            </div>
        </div>
        
        <div class="col-md-6">
            <div class="card">
                <div class="card-header bg-info text-white">
                    <h5 class="mb-0">Available Doctors This Week</h5>
                </div>
                <div class="card-body">
                    {% if available_doctors %}
                    <div class="list-group">
                        {% for doctor in available_doctors[:5] %}
                        <div class="list-group-item">
                            <div class="d-flex justify-content-between align-items-center">
                                <div>
                                    <h6 class="mb-1">Dr. {{ doctor.name }}</h6>
                                    <p class="mb-1">{{ doctor.specialization }}</p>
                                    <small>{{ doctor.experience_years or 0 }} years experience</small>
                                </div>
                                <a href="{{ url_for('patient_book_appointment', doctor_id=doctor.id) }}" class="btn btn-sm btn-success">Book</a>
                            </div>
                        </div>
                        {% endfor %}
                    </div>
                    {% else %}
                    <p class="text-muted">No doctors available this week</p>
                    {% endif %}
                    <div class="mt-3">
                        <a href="{{ url_for('patient_doctors') }}" class="btn btn-info">Browse All Doctors</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'patient/doctors.html': '''{% extends "base.html" %}

{% block title %}Find Doctors{% endblock %}

{% block content %}
<div class="container">
    <h2 class="mb-4">Find Doctors</h2>
    
    <div class="card mb-4">
        <div class="card-body">
            <form method="GET" class="row g-3">
                <div class="col-md-5">
                    <input type="text" class="form-control" name="search" placeholder="Search by doctor name" value="{{ request.args.get('search', '') }}">
                </div>
                <div class="col-md-5">
                    <select class="form-select" name="specialization">
                        <option value="">All Specializations</option>
                        {% for dept in departments %}
                        <option value="{{ dept.name }}" {% if request.args.get('specialization') == dept.name %}selected{% endif %}>
                            {{ dept.name }}
                        </option>
                        {% endfor %}
                    </select>
                </div>
                <div class="col-md-2">
                    <button type="submit" class="btn btn-primary w-100">Search</button>
                </div>
            </form>
        </div>
    </div>
    
    <div class="row">
        {% for doctor in doctors %}
        <div class="col-md-6 mb-4">
            <div class="card h-100">
                <div class="card-body">
                    <h5 class="card-title">Dr. {{ doctor.name }}</h5>
                    <p class="card-text">
                        <strong>Specialization:</strong> {{ doctor.specialization }}<br>
                        <strong>Experience:</strong> {{ doctor.experience_years or 0 }} years<br>
                        <strong>Qualification:</strong> {{ doctor.qualification or 'N/A' }}<br>
                        <strong>Email:</strong> {{ doctor.email }}<br>
                        <strong>Phone:</strong> {{ doctor.phone or 'N/A' }}
                    </p>
                    <a href="{{ url_for('patient_book_appointment', doctor_id=doctor.id) }}" class="btn btn-primary">Book Appointment</a>
                </div>
            </div>
        </div>
        {% endfor %}
    </div>
    
    {% if not doctors %}
    <div class="alert alert-info">
        No doctors found matching your criteria.
    </div>
    {% endif %}
</div>
{% endblock %}''',

    'patient/book_appointment.html': '''{% extends "base.html" %}

{% block title %}Book Appointment{% endblock %}

{% block content %}
<div class="container">
    <h2 class="mb-4">Book Appointment with Dr. {{ doctor.name }}</h2>
    
    <div class="row">
        <div class="col-md-4">
            <div class="card">
                <div class="card-header bg-info text-white">
                    <h5 class="mb-0">Doctor Information</h5>
                </div>
                <div class="card-body">
                    <h5>Dr. {{ doctor.name }}</h5>
                    <p>
                        <strong>Specialization:</strong> {{ doctor.specialization }}<br>
                        <strong>Experience:</strong> {{ doctor.experience_years or 0 }} years<br>
                        <strong>Qualification:</strong> {{ doctor.qualification or 'N/A' }}
                    </p>
                </div>
            </div>
        </div>
        
        <div class="col-md-8">
            <div class="card">
                <div class="card-header bg-primary text-white">
                    <h5 class="mb-0">Book Appointment</h5>
                </div>
                <div class="card-body">
                    {% if availability %}
                    <form method="POST">
                        <div class="mb-3">
                            <label for="appointment_date" class="form-label">Select Date *</label>
                            <select class="form-select" id="appointment_date" name="appointment_date" required>
                                <option value="">Choose a date</option>
                                {% for avail in availability %}
                                <option value="{{ avail.date }}">
                                    {{ avail.date.strftime('%A, %B %d, %Y') }} 
                                    ({{ avail.start_time }} - {{ avail.end_time }})
                                </option>
                                {% endfor %}
                            </select>
                        </div>
                        
                        <div class="mb-3">
                            <label for="appointment_time" class="form-label">Select Time *</label>
                            <select class="form-select" id="appointment_time" name="appointment_time" required>
                                <option value="">Choose a time</option>
                                <option value="09:00">09:00 AM</option>
                                <option value="10:00">10:00 AM</option>
                                <option value="11:00">11:00 AM</option>
                                <option value="12:00">12:00 PM</option>
                                <option value="14:00">02:00 PM</option>
                                <option value="15:00">03:00 PM</option>
                                <option value="16:00">04:00 PM</option>
                                <option value="17:00">05:00 PM</option>
                            </select>
                        </div>
                        
                        <div class="mb-3">
                            <label for="reason" class="form-label">Reason for Visit</label>
                            <textarea class="form-control" id="reason" name="reason" rows="3" placeholder="Describe your symptoms or reason for consultation..."></textarea>
                        </div>
                        
                        <div class="mt-4">
                            <button type="submit" class="btn btn-primary">Book Appointment</button>
                            <a href="{{ url_for('patient_doctors') }}" class="btn btn-secondary">Cancel</a>
                        </div>
                    </form>
                    {% else %}
                    <div class="alert alert-warning">
                        This doctor has no available slots for the next 7 days. Please check back later or choose another doctor.
                    </div>
                    <a href="{{ url_for('patient_doctors') }}" class="btn btn-primary">Browse Other Doctors</a>
                    {% endif %}
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'patient/appointments.html': '''{% extends "base.html" %}

{% block title %}My Appointments{% endblock %}

{% block content %}
<div class="container">
    <h2 class="mb-4">My Appointments</h2>
    
    <div class="card">
        <div class="card-body">
            {% if appointments %}
            <div class="table-responsive">
                <table class="table table-hover">
                    <thead>
                        <tr>
                            <th>Doctor</th>
                            <th>Specialization</th>
                            <th>Date</th>
                            <th>Time</th>
                            <th>Status</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for apt in appointments %}
                        <tr>
                            <td>Dr. {{ apt.doctor.name }}</td>
                            <td>{{ apt.doctor.specialization }}</td>
                            <td>{{ apt.appointment_date }}</td>
                            <td>{{ apt.appointment_time }}</td>
                            <td><span class="badge status-{{ apt.status.lower() }}">{{ apt.status }}</span></td>
                            <td>
                                {% if apt.status == 'Booked' %}
                                <a href="{{ url_for('patient_cancel_appointment', id=apt.id) }}" class="btn btn-sm btn-danger" onclick="return confirm('Cancel this appointment?')">Cancel</a>
                                {% elif apt.status == 'Completed' %}
                                <span class="text-muted">Completed</span>
                                {% endif %}
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
            {% else %}
            <p class="text-muted">No appointments found.</p>
            <a href="{{ url_for('patient_doctors') }}" class="btn btn-primary">Book an Appointment</a>
            {% endif %}
        </div>
    </div>
</div>
{% endblock %}''',

    'patient/history.html': '''{% extends "base.html" %}

{% block title %}My Treatment History{% endblock %}

{% block content %}
<div class="container">
    <h2 class="mb-4">My Treatment History</h2>
    
    {% if appointments %}
        {% for apt in appointments %}
        <div class="card mb-4">
            <div class="card-header bg-success text-white">
                <div class="row">
                    <div class="col-md-6">
                        <h5 class="mb-0">Dr. {{ apt.doctor.name }}</h5>
                        <small>{{ apt.doctor.specialization }}</small>
                    </div>
                    <div class="col-md-6 text-end">
                        <strong>{{ apt.appointment_date }}</strong> at {{ apt.appointment_time }}
                    </div>
                </div>
            </div>
            <div class="card-body">
                {% if apt.treatment %}
                <div class="row">
                    <div class="col-md-12 mb-3">
                        <h6 class="text-primary"><i class="fas fa-stethoscope"></i> Diagnosis:</h6>
                        <p>{{ apt.treatment.diagnosis }}</p>
                    </div>
                </div>
                
                {% if apt.treatment.prescription %}
                <div class="row">
                    <div class="col-md-12 mb-3">
                        <h6 class="text-success"><i class="fas fa-prescription"></i> Prescription:</h6>
                        <p>{{ apt.treatment.prescription }}</p>
                    </div>
                </div>
                {% endif %}
                
                {% if apt.treatment.notes %}
                <div class="row">
                    <div class="col-md-12">
                        <h6 class="text-info"><i class="fas fa-notes-medical"></i> Additional Notes:</h6>
                        <p>{{ apt.treatment.notes }}</p>
                    </div>
                </div>
                {% endif %}
                
                <div class="mt-3">
                    <small class="text-muted">
                        <i class="fas fa-calendar"></i> Treatment Date: {{ apt.treatment.created_at.strftime('%B %d, %Y at %I:%M %p') }}
                    </small>
                </div>
                {% else %}
                <p class="text-muted">No treatment details available for this appointment.</p>
                {% endif %}
            </div>
        </div>
        {% endfor %}
    {% else %}
    <div class="alert alert-info">
        <i class="fas fa-info-circle"></i> You don't have any completed appointments yet.
        <br><br>
        <a href="{{ url_for('patient_doctors') }}" class="btn btn-primary">Book Your First Appointment</a>
    </div>
    {% endif %}
</div>
{% endblock %}''',

    'patient/profile.html': '''{% extends "base.html" %}

{% block title %}My Profile{% endblock %}

{% block content %}
<div class="container">
    <div class="row justify-content-center">
        <div class="col-md-8">
            <h2 class="mb-4">My Profile</h2>
            
            <div class="card">
                <div class="card-header bg-primary text-white">
                    <h5 class="mb-0">Profile Information</h5>
                </div>
                <div class="card-body">
                    <form method="POST">
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label for="name" class="form-label">Full Name *</label>
                                <input type="text" class="form-control" id="name" name="name" value="{{ patient.name }}" required>
                            </div>
                            
                            <div class="col-md-6 mb-3">
                                <label for="phone" class="form-label">Phone Number *</label>
                                <input type="tel" class="form-control" id="phone" name="phone" value="{{ patient.phone }}" required>
                            </div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="address" class="form-label">Address</label>
                            <textarea class="form-control" id="address" name="address" rows="2">{{ patient.address or '' }}</textarea>
                        </div>
                        
                        <div class="mb-3">
                            <label for="blood_group" class="form-label">Blood Group</label>
                            <select class="form-select" id="blood_group" name="blood_group">
                                <option value="">Select Blood Group</option>
                                <option value="A+" {% if patient.blood_group == 'A+' %}selected{% endif %}>A+</option>
                                <option value="A-" {% if patient.blood_group == 'A-' %}selected{% endif %}>A-</option>
                                <option value="B+" {% if patient.blood_group == 'B+' %}selected{% endif %}>B+</option>
                                <option value="B-" {% if patient.blood_group == 'B-' %}selected{% endif %}>B-</option>
                                <option value="AB+" {% if patient.blood_group == 'AB+' %}selected{% endif %}>AB+</option>
                                <option value="AB-" {% if patient.blood_group == 'AB-' %}selected{% endif %}>AB-</option>
                                <option value="O+" {% if patient.blood_group == 'O+' %}selected{% endif %}>O+</option>
                                <option value="O-" {% if patient.blood_group == 'O-' %}selected{% endif %}>O-</option>
                            </select>
                        </div>
                        
                        <div class="alert alert-info">
                            <strong>Email:</strong> {{ patient.email }} (cannot be changed)<br>
                            <strong>Gender:</strong> {{ patient.gender or 'N/A' }}<br>
                            <strong>Date of Birth:</strong> {{ patient.date_of_birth or 'N/A' }}
                        </div>
                        
                        <div class="mt-4">
                            <button type="submit" class="btn btn-primary">Update Profile</button>
                            <a href="{{ url_for('patient_dashboard') }}" class="btn btn-secondary">Cancel</a>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}'''
}

def create_templates():
    """Create all patient template files"""
    
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('templates/patient', exist_ok=True)
    os.makedirs('templates/doctor', exist_ok=True)
    
    for filename, content in templates.items():
        filepath = os.path.join('templates', filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        with open(filepath, 'w') as f:
            f.write(content)
        
        print(f"Created: {filepath}")
    
    print("\n✅ All patient template files created successfully!")
    print("\n🎉 Setup Complete! Your Hospital Management System is ready.")
    print("\nNext steps:")
    print("1. Run: python app.py")
    print("2. Open: http://127.0.0.1:5000")
    print("3. Login as admin: admin@hospital.com / admin123")

if __name__ == '__main__':
    create_templates()