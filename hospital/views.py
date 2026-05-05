from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Doctor, Patient, Appointment, Service, DoctorAvailability
from .forms import PatientRegistrationForm, AppointmentForm
import json
from django.core.serializers.json import DjangoJSONEncoder
from django.contrib.auth import authenticate, login 

def home(request):
    services = Service.objects.all()
    return render(request, 'home.html', {'services': services})
def patient_register(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            if not Patient.objects.filter(user=user).exists():
                Patient.objects.create(
                    user=user,
                    age=request.POST.get('age'),
                    contact=request.POST.get('contact'),
                    address=request.POST.get('address')
                )
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('dashboard')
    else:
        form = PatientRegistrationForm()
    return render(request, 'patient_register.html', {'form': form})


@login_required
def dashboard(request):
    try:
        patient = Patient.objects.get(user=request.user)
        appointments = Appointment.objects.filter(patient=patient).order_by('-created_at')
    except Patient.DoesNotExist:
        appointments = []
    return render(request, 'dashboard.html', {'appointments': appointments})

@login_required
def doctors_list(request):
    doctors = Doctor.objects.all().order_by('specialization', 'name')
    for doctor in doctors:
        slot = DoctorAvailability.objects.filter(doctor=doctor, is_booked=False).first()
        doctor.next_available_slot = slot
    return render(request, 'doctors.html', {'doctors': doctors})


@login_required
def book_appointment(request, doctor_id=None):  # ✅ accepts doctor_id from URL
    doctor = None
    if doctor_id:
        doctor = get_object_or_404(Doctor, id=doctor_id)
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            try:
                appointment.patient = Patient.objects.get(user=request.user)
            except Patient.DoesNotExist:
                messages.error(request, "Please complete your patient profile before booking.")
                return redirect('dashboard') 

            appointment.save()
            messages.success(request, 'Appointment booked successfully!')
            return redirect('dashboard')
    else:
        form = AppointmentForm()
        if doctor:
            form.fields['doctor'].initial = doctor

    # Doctor availability logic...
    doctors = Doctor.objects.all()
    doctor_availability = {}
    for d in doctors:
        availability = DoctorAvailability.objects.filter(
            doctor=d, is_booked=False
        ).first()
        doctor_availability[str(d.id)] = {
            'date': availability.available_date.strftime('%Y-%m-%d') if availability else '',
            'time': availability.available_time.strftime('%H:%M') if availability else ''
        }

    context = {
        'form': form,
        'doctor': doctor,
        'doctor_availability_json': json.dumps(doctor_availability, cls=DjangoJSONEncoder)
    }
    return render(request, 'book_appointment.html', context)


@login_required
def appointment_details(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id, 
                                  patient__user=request.user)
    return render(request, 'appointment_details.html', {'appointment': appointment})

def patient_login(request):  
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')
def admin_login(request):
    return render(request, 'admin_login.html')




