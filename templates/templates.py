"""
Script to create all HTML template files for Hospital Management System
Run this script to automatically generate all template directories and files
"""

import os

# Define template contents
templates = {
    'index.html': '''{% extends "base.html" %}

{% block title %}Home - Hospital Management System{% endblock %}

{% block content %}
<div class="container py-5">
    <div class="row">
        <div class="col-lg-12 text-center mb-5">
            <h1 class="display-4 fw-bold text-primary">Welcome to Hospital Management System</h1>
            <p class="lead">Efficient Healthcare Management for Modern Hospitals</p>
        </div>
    </div>
    
    <div class="row g-4">
        <div class="col-md-4">
            <div class="card h-100 text-center">
                <div class="card-body">
                    <i class="fas fa-user-shield fa-4x text-primary mb-3"></i>
                    <h3 class="card-title">Admin</h3>
                    <p class="card-text">Manage doctors, patients, and appointments efficiently.</p>
                    <a href="{{ url_for('login') }}" class="btn btn-primary">Admin Login</a>
                </div>
            </div>
        </div>
        
        <div class="col-md-4">
            <div class="card h-100 text-center">
                <div class="card-body">
                    <i class="fas fa-user-md fa-4x text-success mb-3"></i>
                    <h3 class="card-title">Doctor</h3>
                    <p class="card-text">View appointments, manage patient records, and treatments.</p>
                    <a href="{{ url_for('login') }}" class="btn btn-success">Doctor Login</a>
                </div>
            </div>
        </div>
        
        <div class="col-md-4">
            <div class="card h-100 text-center">
                <div class="card-body">
                    <i class="fas fa-user fa-4x text-info mb-3"></i>
                    <h3 class="card-title">Patient</h3>
                    <p class="card-text">Book appointments, view history, and manage your health.</p>
                    <div class="mt-3">
                        <a href="{{ url_for('login') }}" class="btn btn-info me-2">Login</a>
                        <a href="{{ url_for('register') }}" class="btn btn-outline-info">Register</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <div class="row mt-5">
        <div class="col-lg-12">
            <div class="card bg-light">
                <div class="card-body text-center">
                    <h3 class="mb-4">Why Choose Our System?</h3>
                    <div class="row">
                        <div class="col-md-3">
                            <i class="fas fa-calendar-check fa-3x text-primary mb-2"></i>
                            <h5>Easy Scheduling</h5>
                            <p>Book and manage appointments with ease</p>
                        </div>
                        <div class="col-md-3">
                            <i class="fas fa-notes-medical fa-3x text-success mb-2"></i>
                            <h5>Digital Records</h5>
                            <p>Access medical history anytime, anywhere</p>
                        </div>
                        <div class="col-md-3">
                            <i class="fas fa-lock fa-3x text-warning mb-2"></i>
                            <h5>Secure System</h5>
                            <p>Your data is protected and confidential</p>
                        </div>
                        <div class="col-md-3">
                            <i class="fas fa-clock fa-3x text-info mb-2"></i>
                            <h5>24/7 Access</h5>
                            <p>Manage healthcare needs at any time</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'login.html': '''{% extends "base.html" %}

{% block title %}Login - Hospital Management System{% endblock %}

{% block content %}
<div class="container">
    <div class="row justify-content-center mt-5">
        <div class="col-md-6">
            <div class="card shadow">
                <div class="card-header bg-primary text-white text-center">
                    <h4><i class="fas fa-sign-in-alt"></i> Login</h4>
                </div>
                <div class="card-body p-4">
                    <form method="POST">
                        <div class="mb-3">
                            <label for="user_type" class="form-label">Login As</label>
                            <select class="form-select" id="user_type" name="user_type" required>
                                <option value="">Select User Type</option>
                                <option value="admin">Admin</option>
                                <option value="doctor">Doctor</option>
                                <option value="patient">Patient</option>
                            </select>
                        </div>
                        
                        <div class="mb-3">
                            <label for="email" class="form-label">Email Address</label>
                            <input type="email" class="form-control" id="email" name="email" required>
                        </div>
                        
                        <div class="mb-3">
                            <label for="password" class="form-label">Password</label>
                            <input type="password" class="form-control" id="password" name="password" required>
                        </div>
                        
                        <div class="d-grid">
                            <button type="submit" class="btn btn-primary">Login</button>
                        </div>
                    </form>
                    
                    <div class="text-center mt-3">
                        <p>Don't have an account? <a href="{{ url_for('register') }}">Register as Patient</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'register.html': '''{% extends "base.html" %}

{% block title %}Patient Registration{% endblock %}

{% block content %}
<div class="container">
    <div class="row justify-content-center mt-4">
        <div class="col-md-8">
            <div class="card shadow">
                <div class="card-header bg-info text-white text-center">
                    <h4><i class="fas fa-user-plus"></i> Patient Registration</h4>
                </div>
                <div class="card-body p-4">
                    <form method="POST">
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label for="name" class="form-label">Full Name *</label>
                                <input type="text" class="form-control" id="name" name="name" required>
                            </div>
                            
                            <div class="col-md-6 mb-3">
                                <label for="email" class="form-label">Email Address *</label>
                                <input type="email" class="form-control" id="email" name="email" required>
                            </div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label for="password" class="form-label">Password *</label>
                                <input type="password" class="form-control" id="password" name="password" required minlength="6">
                            </div>
                            
                            <div class="col-md-6 mb-3">
                                <label for="phone" class="form-label">Phone Number *</label>
                                <input type="tel" class="form-control" id="phone" name="phone" required>
                            </div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label for="date_of_birth" class="form-label">Date of Birth</label>
                                <input type="date" class="form-control" id="date_of_birth" name="date_of_birth">
                            </div>
                            
                            <div class="col-md-6 mb-3">
                                <label for="gender" class="form-label">Gender</label>
                                <select class="form-select" id="gender" name="gender">
                                    <option value="">Select Gender</option>
                                    <option value="Male">Male</option>
                                    <option value="Female">Female</option>
                                    <option value="Other">Other</option>
                                </select>
                            </div>
                        </div>
                        
                        <div class="mb-3">
                            <label for="address" class="form-label">Address</label>
                            <textarea class="form-control" id="address" name="address" rows="2"></textarea>
                        </div>
                        
                        <div class="mb-3">
                            <label for="blood_group" class="form-label">Blood Group</label>
                            <select class="form-select" id="blood_group" name="blood_group">
                                <option value="">Select Blood Group</option>
                                <option value="A+">A+</option>
                                <option value="A-">A-</option>
                                <option value="B+">B+</option>
                                <option value="B-">B-</option>
                                <option value="AB+">AB+</option>
                                <option value="AB-">AB-</option>
                                <option value="O+">O+</option>
                                <option value="O-">O-</option>
                            </select>
                        </div>
                        
                        <div class="d-grid">
                            <button type="submit" class="btn btn-info">Register</button>
                        </div>
                    </form>
                    
                    <div class="text-center mt-3">
                        <p>Already have an account? <a href="{{ url_for('login') }}">Login here</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',

    'admin/dashboard.html': '''{% extends "base.html" %}

{% block title %}Admin Dashboard{% endblock %}

{% block sidebar %}
<nav class="col-md-3 col-lg-2 d-md-block sidebar collapse">
    <div class="position-sticky pt-3">
        <ul class="nav flex-column">
            <li class="nav-item">
                <a class="nav-link active" href="{{ url_for('admin_dashboard') }}">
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
                <a class="nav-link" href="{{ url_for('admin_appointments') }}">
                    <i class="fas fa-calendar"></i> Appointments
                </a>
            </li>
        </ul>
    </div>
</nav>
{% endblock %}

{% block content %}
<h2 class="mb-4">Admin Dashboard</h2>

<div class="row">
    <div class="col-md-3">
        <div class="card stat-card bg-primary text-white">
            <div class="card-body">
                <h5 class="card-title">Total Doctors</h5>
                <h2 class="mb-0">{{ total_doctors }}</h2>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card stat-card bg-success text-white">
            <div class="card-body">
                <h5 class="card-title">Total Patients</h5>
                <h2 class="mb-0">{{ total_patients }}</h2>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card stat-card bg-info text-white">
            <div class="card-body">
                <h5 class="card-title">Total Appointments</h5>
                <h2 class="mb-0">{{ total_appointments }}</h2>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card stat-card bg-warning text-white">
            <div class="card-body">
                <h5 class="card-title">Upcoming</h5>
                <h2 class="mb-0">{{ upcoming_appointments }}</h2>
            </div>
        </div>
    </div>
</div>

<div class="card mt-4">
    <div class="card-header">
        <h5 class="mb-0">Recent Appointments</h5>
    </div>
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
                    </tr>
                </thead>
                <tbody>
                    {% for appointment in recent_appointments %}
                    <tr>
                        <td>{{ appointment.id }}</td>
                        <td>{{ appointment.patient.name }}</td>
                        <td>Dr. {{ appointment.doctor.name }}</td>
                        <td>{{ appointment.appointment_date }}</td>
                        <td>{{ appointment.appointment_time }}</td>
                        <td><span class="badge status-{{ appointment.status.lower() }}">{{ appointment.status }}</span></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}''',

    'admin/doctors.html': '''{% extends "base.html" %}

{% block title %}Manage Doctors{% endblock %}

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
<div class="d-flex justify-content-between align-items-center mb-4">
    <h2>Manage Doctors</h2>
    <a href="{{ url_for('admin_add_doctor') }}" class="btn btn-primary">
        <i class="fas fa-plus"></i> Add Doctor
    </a>
</div>

<div class="card mb-3">
    <div class="card-body">
        <form method="GET" class="row g-3">
            <div class="col-auto">
                <input type="text" class="form-control" name="search" placeholder="Search by name or specialization" value="{{ request.args.get('search', '') }}">
            </div>
            <div class="col-auto">
                <button type="submit" class="btn btn-primary">Search</button>
                <a href="{{ url_for('admin_doctors') }}" class="btn btn-secondary">Clear</a>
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
                        <th>Specialization</th>
                        <th>Phone</th>
                        <th>Experience</th>
                        <th>Status</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {% for doctor in doctors %}
                    <tr>
                        <td>{{ doctor.id }}</td>
                        <td>Dr. {{ doctor.name }}</td>
                        <td>{{ doctor.email }}</td>
                        <td>{{ doctor.specialization }}</td>
                        <td>{{ doctor.phone or 'N/A' }}</td>
                        <td>{{ doctor.experience_years or '0' }} years</td>
                        <td>
                            {% if doctor.is_active %}
                            <span class="badge bg-success">Active</span>
                            {% else %}
                            <span class="badge bg-danger">Inactive</span>
                            {% endif %}
                        </td>
                        <td>
                            <a href="{{ url_for('admin_edit_doctor', id=doctor.id) }}" class="btn btn-sm btn-warning">
                                <i class="fas fa-edit"></i>
                            </a>
                            {% if doctor.is_active %}
                            <a href="{{ url_for('admin_delete_doctor', id=doctor.id) }}" class="btn btn-sm btn-danger" onclick="return confirm('Are you sure?')">
                                <i class="fas fa-trash"></i>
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
{% endblock %}'''
}

def create_templates():
    """Create all template directories and files"""
    
    # Create main templates directory
    os.makedirs('templates', exist_ok=True)
    
    # Create subdirectories
    subdirs = ['admin', 'doctor', 'patient']
    for subdir in subdirs:
        os.makedirs(f'templates/{subdir}', exist_ok=True)
    
    # Create template files
    for filename, content in templates.items():
        filepath = os.path.join('templates', filename)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        
        with open(filepath, 'w') as f:
            f.write(content)
        
        print(f"Created: {filepath}")
    
    print("\n✅ All template files created successfully!")
    print("\nNext steps:")
    print("1. Run: python app.py")
    print("2. Open browser: http://127.0.0.1:5000")
    print("3. Login as admin: admin@hospital.com / admin123")

if __name__ == '__main__':
    create_templates()