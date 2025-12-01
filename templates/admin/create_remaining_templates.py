"""
Script to create all remaining template files
Run this after create_templates.py
"""

import os

templates = {
    'admin/add_doctor.html': '''{% extends "base.html" %}

{% block title %}Add Doctor{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('admin_doctors') }}">
                    <i class="fas fa-user-md"></i> Doctors
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_patients') }}">
                    <i class="fas fa-users"></i> Patients
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_appointments') }}">
                    <i class="fas fa-calendar"></i> Appointments
                </a>
            </li>
        </ul>
    </div>
</nav>
{% endblock %}

{% block content %}
<h2 class="mb-4">Add New Doctor</h2>

<div class="card">
    <div class="card-body">
        <form method="POST">
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="name" class="form-label">Full Name *</label>
                    <input type="text" class="form-control" id="name" name="name" required>
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="email" class="form-label">Email *</label>
                    <input type="email" class="form-control" id="email" name="email" required>
                </div>
            </div>
            
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="password" class="form-label">Password *</label>
                    <input type="password" class="form-control" id="password" name="password" required minlength="6">
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="phone" class="form-label">Phone</label>
                    <input type="tel" class="form-control" id="phone" name="phone">
                </div>
            </div>
            
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="specialization" class="form-label">Specialization *</label>
                    <input type="text" class="form-control" id="specialization" name="specialization" required>
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="department_id" class="form-label">Department</label>
                    <select class="form-select" id="department_id" name="department_id">
                        <option value="">Select Department</option>
                        {% for dept in departments %}
                        <option value="{{ dept.id }}">{{ dept.name }}</option>
                        {% endfor %}
                    </select>
                </div>
            </div>
            
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="experience_years" class="form-label">Years of Experience</label>
                    <input type="number" class="form-control" id="experience_years" name="experience_years" min="0">
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="qualification" class="form-label">Qualification</label>
                    <input type="text" class="form-control" id="qualification" name="qualification" placeholder="e.g., MBBS, MD">
                </div>
            </div>
            
            <div class="mt-4">
                <button type="submit" class="btn btn-primary">Add Doctor</button>
                <a href="{{ url_for('admin_doctors') }}" class="btn btn-secondary">Cancel</a>
            </div>
        </form>
    </div>
</div>
{% endblock %}''',

    'admin/edit_doctor.html': '''{% extends "base.html" %}

{% block title %}Edit Doctor{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('admin_doctors') }}">
                    <i class="fas fa-user-md"></i> Doctors
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_patients') }}">
                    <i class="fas fa-users"></i> Patients
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_appointments') }}">
                    <i class="fas fa-calendar"></i> Appointments
                </a>
            </li>
        </ul>
    </div>
</nav>
{% endblock %}

{% block content %}
<h2 class="mb-4">Edit Doctor: {{ doctor.name }}</h2>

<div class="card">
    <div class="card-body">
        <form method="POST">
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="name" class="form-label">Full Name *</label>
                    <input type="text" class="form-control" id="name" name="name" value="{{ doctor.name }}" required>
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="phone" class="form-label">Phone</label>
                    <input type="tel" class="form-control" id="phone" name="phone" value="{{ doctor.phone or '' }}">
                </div>
            </div>
            
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="specialization" class="form-label">Specialization *</label>
                    <input type="text" class="form-control" id="specialization" name="specialization" value="{{ doctor.specialization }}" required>
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="department_id" class="form-label">Department</label>
                    <select class="form-select" id="department_id" name="department_id">
                        <option value="">Select Department</option>
                        {% for dept in departments %}
                        <option value="{{ dept.id }}" {% if doctor.department_id == dept.id %}selected{% endif %}>
                            {{ dept.name }}
                        </option>
                        {% endfor %}
                    </select>
                </div>
            </div>
            
            <div class="row">
                <div class="col-md-6 mb-3">
                    <label for="experience_years" class="form-label">Years of Experience</label>
                    <input type="number" class="form-control" id="experience_years" name="experience_years" value="{{ doctor.experience_years or '' }}" min="0">
                </div>
                
                <div class="col-md-6 mb-3">
                    <label for="qualification" class="form-label">Qualification</label>
                    <input type="text" class="form-control" id="qualification" name="qualification" value="{{ doctor.qualification or '' }}">
                </div>
            </div>
            
            <div class="alert alert-info">
                <strong>Email:</strong> {{ doctor.email }} (cannot be changed)
            </div>
            
            <div class="mt-4">
                <button type="submit" class="btn btn-primary">Update Doctor</button>
                <a href="{{ url_for('admin_doctors') }}" class="btn btn-secondary">Cancel</a>
            </div>
        </form>
    </div>
</div>
{% endblock %}''',

    'admin/patients.html': '''{% extends "base.html" %}

{% block title %}Manage Patients{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_doctors') }}">
                    <i class="fas fa-user-md"></i> Doctors
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('admin_patients') }}">
                    <i class="fas fa-users"></i> Patients
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_appointments') }}">
                    <i class="fas fa-calendar"></i> Appointments
                </a>
            </li>
        </ul>
    </div>
</nav>
{% endblock %}

{% block content %}
<h2 class="mb-4">Manage Patients</h2>

<div class="card mb-3">
    <div class="card-body">
        <form method="GET" class="row g-3">
            <div class="col-auto">
                <input type="text" class="form-control" name="search" placeholder="Search by name, email, or phone" value="{{ request.args.get('search', '') }}">
            </div>
            <div class="col-auto">
                <button type="submit" class="btn btn-primary">Search</button>
                <a href="{{ url_for('admin_patients') }}" class="btn btn-secondary">Clear</a>
            </div>
        </form>
    </div>
</div>

<div class="card">
    <div class="card-body">
        <div class="table-responsive">
            <table class="table table-hover">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Gender</th>
                        <th>Blood Group</th>
                        <th>Registered</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    {% for patient in patients %}
                    <tr>
                        <td>{{ patient.id }}</td>
                        <td>{{ patient.name }}</td>
                        <td>{{ patient.email }}</td>
                        <td>{{ patient.phone }}</td>
                        <td>{{ patient.gender or 'N/A' }}</td>
                        <td>{{ patient.blood_group or 'N/A' }}</td>
                        <td>{{ patient.created_at.strftime('%Y-%m-%d') }}</td>
                        <td>
                            {% if patient.is_active %}
                            <span class="badge bg-success">Active</span>
                            {% else %}
                            <span class="badge bg-danger">Inactive</span>
                            {% endif %}
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}''',

    'admin/appointments.html': '''{% extends "base.html" %}

{% block title %}All Appointments{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_doctors') }}">
                    <i class="fas fa-user-md"></i> Doctors
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('admin_patients') }}">
                    <i class="fas fa-users"></i> Patients
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('admin_appointments') }}">
                    <i class="fas fa-calendar"></i> Appointments
                </a>
            </li>
        </ul>
    </div>
</nav>
{% endblock %}

{% block content %}
<h2 class="mb-4">All Appointments</h2>

<div class="card">
    <div class="card-body">
        <div class="table-responsive">
            <table class="table table-hover">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Patient</th>
                        <th>Doctor</th>
                        <th>Date</th>
                        <th>Time</th>
                        <th>Status</th>
                        <th>Booked On</th>
                    </tr>
                </thead>
                <tbody>
                    {% for apt in appointments %}
                    <tr>
                        <td>{{ apt.id }}</td>
                        <td>{{ apt.patient.name }}</td>
                        <td>Dr. {{ apt.doctor.name }}<br><small class="text-muted">{{ apt.doctor.specialization }}</small></td>
                        <td>{{ apt.appointment_date }}</td>
                        <td>{{ apt.appointment_time }}</td>
                        <td><span class="badge status-{{ apt.status.lower() }}">{{ apt.status }}</span></td>
                        <td>{{ apt.created_at.strftime('%Y-%m-%d %H:%M') }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}''',

    'doctor/appointments.html': '''{% extends "base.html" %}

{% block title %}My Appointments{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('doctor_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('doctor_appointments') }}">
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
<h2 class="mb-4">My Appointments</h2>

<div class="card">
    <div class="card-body">
        <div class="table-responsive">
            <table class="table table-hover">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Patient</th>
                        <th>Date</th>
                        <th>Time</th>
                        <th>Reason</th>
                        <th>Status</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {% for apt in appointments %}
                    <tr>
                        <td>{{ apt.id }}</td>
                        <td>
                            {{ apt.patient.name }}<br>
                            <small class="text-muted">{{ apt.patient.phone }}</small>
                        </td>
                        <td>{{ apt.appointment_date }}</td>
                        <td>{{ apt.appointment_time }}</td>
                        <td>{{ apt.reason or 'N/A' }}</td>
                        <td><span class="badge status-{{ apt.status.lower() }}">{{ apt.status }}</span></td>
                        <td>
                            {% if apt.status == 'Booked' %}
                            <a href="{{ url_for('doctor_complete_appointment', id=apt.id) }}" class="btn btn-sm btn-success">
                                <i class="fas fa-check"></i> Complete
                            </a>
                            {% elif apt.status == 'Completed' %}
                            <a href="{{ url_for('doctor_patient_history', id=apt.patient_id) }}" class="btn btn-sm btn-info">
                                <i class="fas fa-history"></i> History
                            </a>
                            {% endif %}
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}''',

    'doctor/complete_appointment.html': '''{% extends "base.html" %}

{% block title %}Complete Appointment{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('doctor_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('doctor_appointments') }}">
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
<h2 class="mb-4">Complete Appointment</h2>

<div class="row">
    <div class="col-md-4">
        <div class="card mb-4">
            <div class="card-header bg-info text-white">
                <h5 class="mb-0">Appointment Details</h5>
            </div>
            <div class="card-body">
                <p><strong>Patient:</strong> {{ appointment.patient.name }}</p>
                <p><strong>Date:</strong> {{ appointment.appointment_date }}</p>
                <p><strong>Time:</strong> {{ appointment.appointment_time }}</p>
                <p><strong>Reason:</strong> {{ appointment.reason or 'General checkup' }}</p>
            </div>
        </div>
        
        <div class="card">
            <div class="card-header bg-secondary text-white">
                <h5 class="mb-0">Patient Info</h5>
            </div>
            <div class="card-body">
                <p><strong>Email:</strong> {{ appointment.patient.email }}</p>
                <p><strong>Phone:</strong> {{ appointment.patient.phone }}</p>
                <p><strong>Gender:</strong> {{ appointment.patient.gender or 'N/A' }}</p>
                <p><strong>Blood Group:</strong> {{ appointment.patient.blood_group or 'N/A' }}</p>
            </div>
        </div>
    </div>
    
    <div class="col-md-8">
        <div class="card">
            <div class="card-header bg-success text-white">
                <h5 class="mb-0">Treatment Details</h5>
            </div>
            <div class="card-body">
                <form method="POST">
                    <div class="mb-3">
                        <label for="diagnosis" class="form-label">Diagnosis *</label>
                        <textarea class="form-control" id="diagnosis" name="diagnosis" rows="4" required placeholder="Enter diagnosis details..."></textarea>
                    </div>
                    
                    <div class="mb-3">
                        <label for="prescription" class="form-label">Prescription</label>
                        <textarea class="form-control" id="prescription" name="prescription" rows="4" placeholder="Enter prescription details..."></textarea>
                    </div>
                    
                    <div class="mb-3">
                        <label for="notes" class="form-label">Additional Notes</label>
                        <textarea class="form-control" id="notes" name="notes" rows="3" placeholder="Any additional notes or recommendations..."></textarea>
                    </div>
                    
                    <div class="mt-4">
                        <button type="submit" class="btn btn-success">Complete Appointment</button>
                        <a href="{{ url_for('doctor_appointments') }}" class="btn btn-secondary">Cancel</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'doctor/patient_history.html': '''{% extends "base.html" %}

{% block title %}Patient History{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('doctor_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('doctor_appointments') }}">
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
<div class="d-flex justify-content-between align-items-center mb-4">
    <h2>Patient History: {{ patient.name }}</h2>
    <a href="{{ url_for('doctor_appointments') }}" class="btn btn-secondary">Back to Appointments</a>
</div>

<div class="card mb-4">
    <div class="card-header bg-info text-white">
        <h5 class="mb-0">Patient Information</h5>
    </div>
    <div class="card-body">
        <div class="row">
            <div class="col-md-6">
                <p><strong>Name:</strong> {{ patient.name }}</p>
                <p><strong>Email:</strong> {{ patient.email }}</p>
                <p><strong>Phone:</strong> {{ patient.phone }}</p>
            </div>
            <div class="col-md-6">
                <p><strong>Gender:</strong> {{ patient.gender or 'N/A' }}</p>
                <p><strong>Blood Group:</strong> {{ patient.blood_group or 'N/A' }}</p>
                <p><strong>DOB:</strong> {{ patient.date_of_birth or 'N/A' }}</p>
            </div>
        </div>
    </div>
</div>

<h4 class="mb-3">Treatment History</h4>

{% if appointments %}
    {% for apt in appointments %}
    <div class="card mb-3">
        <div class="card-header">
            <strong>{{ apt.appointment_date }}</strong> at {{ apt.appointment_time }}
        </div>
        <div class="card-body">
            {% if apt.treatment %}
            <div class="row">
                <div class="col-md-12">
                    <h6 class="text-primary">Diagnosis:</h6>
                    <p>{{ apt.treatment.diagnosis }}</p>
                </div>
            </div>
            {% if apt.treatment.prescription %}
            <div class="row mt-3">
                <div class="col-md-12">
                    <h6 class="text-success">Prescription:</h6>
                    <p>{{ apt.treatment.prescription }}</p>
                </div>
            </div>
            {% endif %}
            {% if apt.treatment.notes %}
            <div class="row mt-3">
                <div class="col-md-12">
                    <h6 class="text-info">Notes:</h6>
                    <p>{{ apt.treatment.notes }}</p>
                </div>
            </div>
            {% endif %}
            {% else %}
            <p class="text-muted">No treatment details available</p>
            {% endif %}
        </div>
    </div>
    {% endfor %}
{% else %}
    <div class="alert alert-info">
        No previous appointments found for this patient.
    </div>
{% endif %}
{% endblock %}''',

    'doctor/availability.html': '''{% extends "base.html" %}

{% block title %}My Availability{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('doctor_dashboard') }}">
                    <i class="fas fa-dashboard"></i> Dashboard
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link" href="{{ url_for('doctor_appointments') }}">
                    <i class="fas fa-calendar"></i> Appointments
                </a>
            </li>
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('doctor_availability') }}">
                    <i class="fas fa-clock"></i> My Availability
                </a>
            </li>
        </ul>
    </div>
</nav>
{% endblock %}

{% block content %}
<h2 class="mb-4">Set Availability for Next 7 Days</h2>

<div class="alert alert-info">
    <i class="fas fa-info-circle"></i> Set your availability for the next week. Patients can only book appointments during your available times.
</div>

<form method="POST">
    <div class="card">
        <div class="card-body">
            {% for date in dates %}
            <div class="row mb-4 pb-3 border-bottom">
                <div class="col-md-3">
                    <h5>{{ date.strftime('%A') }}</h5>
                    <p class="text-muted">{{ date.strftime('%B %d, %Y') }}</p>
                </div>
                <div class="col-md-9">
                    <div class="row">
                        <div class="col-md-3">
                            <div class="form-check">
                                <input class="form-check-input" type="checkbox" id="available_{{ loop.index0 }}" name="available_{{ loop.index0 }}" 
                                    {% if date in availability_dict %}checked{% endif %}>
                                <label class="form-check-label" for="available_{{ loop.index0 }}">
                                    Available
                                </label>
                            </div>
                        </div>
                        <div class="col-md-4">
                            <label for="start_time_{{ loop.index0 }}" class="form-label">Start Time</label>
                            <input type="time" class="form-control" id="start_time_{{ loop.index0 }}" name="start_time_{{ loop.index0 }}" 
                                value="{{ availability_dict[date].start_time if date in availability_dict else '09:00' }}">
                        </div>
                        <div class="col-md-4">
                            <label for="end_time_{{ loop.index0 }}" class="form-label">End Time</label>
                            <input type="time" class="form-control" id="end_time_{{ loop.index0 }}" name="end_time_{{ loop.index0 }}" 
                                value="{{ availability_dict[date].end_time if date in availability_dict else '17:00' }}">
                        </div>
                    </div>
                </div>
            </div>
            {% endfor %}
            
            <div class="mt-4">
                <button type="submit" class="btn btn-primary">Save Availability</button>
            </div>
        </div>
    </div>
</form>
{% endblock %}'''
}

# Continue with remaining templates in next part...

def create_templates():
    """Create all remaining template files"""
    
    for filename, content in templates.items():
        filepath = os.path.join('templates', filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        with open(filepath, 'w') as f:
            f.write(content)
        
        print(f"Created: {filepath}")
    
    print("\n✅ Additional template files created successfully!")

if __name__ == '__main__':
    create_templates()