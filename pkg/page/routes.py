from flask import render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash

from pkg.models import db, Doctor, Specialty, Patient, Appointment, User
from pkg.forms import RegisterForm, LoginForm
from . import page_bp


# ---------------- PUBLIC PAGES ----------------

@page_bp.route('/')
def home():
    return render_template('page/index.html')


@page_bp.route('/doctors')
def doctors():
    specialty_slug = request.args.get('specialty')
    if specialty_slug:
        doctors_list = db.session.query(Doctor).filter_by(specialty_slug=specialty_slug).all()
    else:
        doctors_list = db.session.query(Doctor).all()
    return render_template('page/doctors.html', doctors=doctors_list)


@page_bp.route('/specialties/')
def specialties():
    specialties_list = db.session.query(Specialty).all()
    return render_template('page/specialties.html', specialties=specialties_list)


@page_bp.route('/contact/')
def contact():
    return render_template('page/contact.html')


# ---------------- SEED ROUTES ----------------

@page_bp.route('/create/specialties/')
def create_specialties():
    cardiology = Specialty(name='Cardiology', description='Heart and blood vessels')
    dermatology = Specialty(name='Dermatology', description='Skin, hair and nails')
    paediatrics = Specialty(name='Paediatrics', description='Children health')
    general = Specialty(name='General Medicine', description='Everyday care for adults')
    orthopaedics = Specialty(name='Orthopaedics', description='Bones, joints and muscles')
    db.session.add_all([cardiology, dermatology, paediatrics, general, orthopaedics])
    db.session.commit()
    return 'Specialties created successfully'


@page_bp.route('/add/doctors/')
def add_doctors():
    amara = Doctor(first_name='Amara', last_name='Osei', email='amara.osei@clinicmaster.com', phone_number='08030000001', short_name='Amara', specialty_slug='cardiology', conditions='Heart health, hypertension, preventive screening', availability='Mon, Wed, Fri', license_number='MDCN/1001', consultation_fee=15000.00, image_filename='doctor-1.jpg', specialty_id=1)
    daniel = Doctor(first_name='Daniel', last_name='Reyes', email='daniel.reyes@clinicmaster.com', phone_number='08030000002', short_name='Daniel', specialty_slug='general', conditions='Fever, diabetes, hypertension, annual check-ups', availability='Mon - Fri', license_number='MDCN/1002', consultation_fee=10000.00, image_filename='doctor-2.jpg', specialty_id=4)
    priya = Doctor(first_name='Priya', last_name='Nair', email='priya.nair@clinicmaster.com', phone_number='08030000003', short_name='Priya', specialty_slug='paediatrics', conditions='Child growth, vaccinations, childhood illness', availability='Tue, Thu, Sat', license_number='MDCN/1003', consultation_fee=12000.00, image_filename='doctor-3.jpg', specialty_id=3)
    lena = Doctor(first_name='Lena', last_name='Fischer', email='lena.fischer@clinicmaster.com', phone_number='08030000004', short_name='Lena', specialty_slug='dermatology', conditions='Acne, eczema, moles, skin infections', availability='Mon, Wed, Fri', license_number='MDCN/1004', consultation_fee=14000.00, image_filename='doctor-4.jpg', specialty_id=2)
    samuel = Doctor(first_name='Samuel', last_name='Adeyemi', email='samuel.adeyemi@clinicmaster.com', phone_number='08030000005', short_name='Samuel', specialty_slug='general', conditions='Everyday care, infections, chronic conditions', availability='Tue - Sat', license_number='MDCN/1005', consultation_fee=10000.00, image_filename='doctor-5.jpg', specialty_id=4)
    grace = Doctor(first_name='Grace', last_name='Mwangi', email='grace.mwangi@clinicmaster.com', phone_number='08030000006', short_name='Grace', specialty_slug='paediatrics', conditions='Newborn care, nutrition, development', availability='Mon, Thu', license_number='MDCN/1006', consultation_fee=12000.00, image_filename='doctor-6.jpg', specialty_id=3)
    omar = Doctor(first_name='Omar', last_name='Haddad', email='omar.haddad@clinicmaster.com', phone_number='08030000007', short_name='Omar', specialty_slug='cardiology', conditions='Chest pain, ECG, heart rhythm', availability='Wed - Fri', license_number='MDCN/1007', consultation_fee=15000.00, image_filename='doctor-7.jpg', specialty_id=1)
    sofia = Doctor(first_name='Sofia', last_name='Laurent', email='sofia.laurent@clinicmaster.com', phone_number='08030000008', short_name='Sofia', specialty_slug='dermatology', conditions='Hair loss, rashes, cosmetic dermatology', availability='Tue, Fri', license_number='MDCN/1008', consultation_fee=14000.00, image_filename='doctor-8.jpg', specialty_id=2)
    db.session.add_all([amara, daniel, priya, lena, samuel, grace, omar, sofia])
    db.session.commit()
    return 'Doctors created successfully'


# ---------------- ADMIN CRUD (protected) ----------------

@page_bp.route('/admin/doctors')
def admin_doctors():
    if not session.get('user_id') or session.get('role') != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('pages.login'))
    doctors_list = db.session.query(Doctor).all()
    return render_template('page/admin.html', doctors=doctors_list)


@page_bp.route('/admin/doctors/create', methods=['GET', 'POST'])
def admin_create_doctor():
    if not session.get('user_id') or session.get('role') != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('pages.login'))

    if request.method == 'POST':
        fname = request.form.get('first_name')
        lname = request.form.get('last_name')
        availability = request.form.get('availability')
        license_number = request.form.get('license_number')
        if not fname or not lname or not availability or not license_number:
            flash('All fields are required', category='danger')
            return redirect(url_for('pages.admin_create_doctor'))
        d = Doctor(
            first_name=fname, last_name=lname, email=request.form.get('email'),
            phone_number=request.form.get('phone_number'), short_name=fname,
            specialty_slug=request.form.get('specialty_slug'),
            conditions=request.form.get('conditions') or '',
            availability=availability, license_number=license_number,
            consultation_fee=request.form.get('consultation_fee') or None,
            image_filename='doctor-1.jpg',
            specialty_id=request.form.get('specialty_id')
        )
        db.session.add(d)
        db.session.commit()
        flash('Doctor created successfully!')
        return redirect(url_for('pages.admin_doctors'))
    specialties_list = db.session.query(Specialty).all()
    return render_template('page/admin_create.html', specialties=specialties_list)


@page_bp.route('/update/doctor/<int:doctor_id>', methods=['GET', 'POST'])
def update_doctor(doctor_id):
    if not session.get('user_id') or session.get('role') != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('pages.login'))

    d = Doctor.query.get(doctor_id)
    if not d:
        flash('Doctor not found.')
        return redirect(url_for('pages.admin_doctors'))
    if request.method == 'POST':
        d.first_name = request.form.get('first_name')
        d.last_name = request.form.get('last_name')
        d.email = request.form.get('email')
        d.phone_number = request.form.get('phone_number')
        d.availability = request.form.get('availability')
        d.license_number = request.form.get('license_number')
        d.conditions = request.form.get('conditions')
        d.consultation_fee = request.form.get('consultation_fee') or None
        d.specialty_id = request.form.get('specialty_id')
        d.specialty_slug = request.form.get('specialty_slug')
        db.session.commit()
        flash('Doctor updated successfully!')
        return redirect(url_for('pages.admin_doctors'))
    specialties_list = db.session.query(Specialty).all()
    return render_template('page/admin_edit.html', doctor=d, specialties=specialties_list)


@page_bp.route('/delete/doctor/<int:doctor_id>', methods=['POST'])
def delete_doctor(doctor_id):
    if not session.get('user_id') or session.get('role') != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('pages.login'))

    d = db.session.query(Doctor).get(doctor_id)
    if not d:
        flash('Doctor not found.')
        return redirect(url_for('pages.admin_doctors'))
    db.session.delete(d)
    db.session.commit()
    flash('Doctor deleted successfully!')
    return redirect(url_for('pages.admin_doctors'))


# ---------------- AUTH: REGISTER / LOGIN / LOGOUT ----------------

@page_bp.route('/register/', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        password_hash = generate_password_hash(form.password.data)

        user = User(
            email=email,
            password_hash=password_hash,
            role=form.role.data
        )
        db.session.add(user)
        db.session.flush()

        if user.role == 'patient':
            patient = Patient(
                user_id=user.id,
                first_name=form.first_name.data.strip(),
                last_name=form.last_name.data.strip(),
                email=email,
                phone_number=form.phone_number.data.strip() if form.phone_number.data else None
            )
            db.session.add(patient)
        elif user.role == 'doctor':
            doctor = Doctor(
                user_id=user.id,
                first_name=form.first_name.data.strip(),
                last_name=form.last_name.data.strip(),
                email=email,
                phone_number=form.phone_number.data.strip() if form.phone_number.data else None,
                short_name=form.first_name.data.strip(),
                specialty_slug='general',
                conditions='',
                availability='',
                license_number=f'MDCN/{user.id}',
                image_filename='doctor-1.jpg'
            )
            db.session.add(doctor)

        db.session.commit()
        flash('Registration successful. Please log in.', 'success')
        return redirect(url_for('pages.login'))

    return render_template('page/register.html', form=form)


@page_bp.route('/login/', methods=['GET', 'POST'])
def login():
    if session.get('user_id'):
        role = session.get('role')
        if role == 'admin':
            return redirect(url_for('pages.admin_dashboard'))
        elif role == 'doctor':
            return redirect(url_for('pages.doctor_dashboard'))
        return redirect(url_for('pages.patient_dashboard'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data.strip().lower()).first()

        if user and check_password_hash(user.password_hash, form.password.data):
            session['user_id'] = user.id
            session['role'] = user.role
            session['email'] = user.email
            flash('Login successful!', 'success')

            if user.role == 'admin':
                return redirect(url_for('pages.admin_dashboard'))
            elif user.role == 'doctor':
                return redirect(url_for('pages.doctor_dashboard'))
            return redirect(url_for('pages.patient_dashboard'))

        flash('Incorrect email or password', 'danger')

    return render_template('page/login.html', form=form)


@page_bp.route('/logout/', methods=['GET', 'POST'])
def logout():
    session.clear()
    flash('You are now logged out', 'info')
    return redirect(url_for('pages.login'))


# ---------------- ROLE DASHBOARDS ----------------

@page_bp.route('/patient/dashboard/')
def patient_dashboard():
    if not session.get('user_id'):
        flash('You need to be logged in to view this page', 'danger')
        return redirect(url_for('pages.login'))
    if session.get('role') != 'patient':
        flash('Access denied', 'danger')
        return redirect(url_for('pages.login'))
    return render_template('page/patient_dashboard.html')


@page_bp.route('/doctor/dashboard/')
def doctor_dashboard():
    if not session.get('user_id'):
        flash('You need to be logged in to view this page', 'danger')
        return redirect(url_for('pages.login'))
    if session.get('role') != 'doctor':
        flash('Access denied', 'danger')
        return redirect(url_for('pages.login'))
    return render_template('page/doctor_dashboard.html')


@page_bp.route('/admin/dashboard/')
def admin_dashboard():
    if not session.get('user_id'):
        flash('You need to be logged in to view this page', 'danger')
        return redirect(url_for('pages.login'))
    if session.get('role') != 'admin':
        flash('Access denied', 'danger')
        return redirect(url_for('pages.login'))
    return render_template('page/admin_dashboard.html')