from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from accounts.models import User
from .models import Doctor, Patient, Appointment
from .forms import AppointmentForm, DoctorForm, PatientForm

# ------------------------ ROLE BASED ACCESS ------------------------
from django.shortcuts import redirect
from django.http import HttpResponseForbidden

def role_required(*allowed_roles):
    def decorator(view_func):
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect('accounts:login')

            # check whether role is allowed
            if request.user.role not in allowed_roles:
                return HttpResponseForbidden("Forbidden")

            return view_func(request, *args, **kwargs)
        return _wrapped
    return decorator



# ------------------------ ADMIN DASHBOARD ------------------------

@login_required
@role_required('admin')
def admin_dashboard(request):
    doctors = Doctor.objects.count()
    patients = Patient.objects.count()
    appointments = Appointment.objects.count()
    return render(request, 'hospital/admin_dashboard.html', {
        'total_doctors': doctors,
        'total_patients': patients,
        'total_appointments': appointments
    })



# ------------------------ DOCTOR DASHBOARD ------------------------
@login_required
@role_required('doctor')
def doctor_dashboard(request):
    doc = get_object_or_404(Doctor, user=request.user)
    # appointments = Appointment.objects.filter(doctor=doc).order_by('date', 'time')
      # Fetch ALL appointments from database
    appointments = Appointment.objects.all().order_by('-date', '-time')
    return render(request, 'hospital/doctor_dashboard.html', {
        'appointments': appointments
    })


# ------------------------ PATIENT DASHBOARD ------------------------
@login_required
@role_required('patient')
def patient_dashboard(request):
    # pat = get_object_or_404(Patient, user=request.user)
    # appointments = Appointment.objects.filter(patient=pat).order_by('-date')
    doctors = Doctor.objects.all()  # fetch all doctors
    return render(request, 'hospital/patient_dashboard.html',
     {
        # 'appointments': appointments
        'doctors': doctors
    })


# ------------------------ PATIENT CREATE APPOINTMENT ------------------------
@login_required
@role_required('patient')
def create_appointment(request):
    pat = get_object_or_404(Patient, user=request.user)
    print(request.method)
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            ap = form.save(commit=False)
            ap.patient = pat
            ap.save()
            return redirect('hospital:patient_dashboard')
    else:
        form = AppointmentForm()
    return render(request, 'hospital/appointment_create.html', {'form': form})


# ------------------------ ADMIN APPOINTMENT LIST ------------------------
@login_required
@role_required('admin', 'patient')
def appointments_list(request):
    appointments = Appointment.objects.all().order_by('-created_at')
    return render(request, 'hospital/appointments_list.html', {
        'appointments': appointments
    })


# ------------------------ ADMIN CHANGE STATUS ------------------------
@login_required
@role_required('admin')
def change_status(request, pk, status):
    ap = get_object_or_404(Appointment, pk=pk)
    if status in dict(Appointment.STATUS):
        ap.status = status
        ap.save()
    return redirect('hospital:appointments_list')


# =====================================================================
#                    ** ADMIN DOCTOR CRUD **
# =====================================================================

@login_required
@role_required('admin')
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'hospital/doctor_list.html', {'doctors': doctors})


@login_required
@role_required('admin')
def doctor_create(request):
    if request.method == "POST":
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("hospital:doctor_list")
    else:
        form = DoctorForm()
    return render(request, 'hospital/doctor_form.html', {'form': form})


@login_required
@role_required('admin')
def doctor_edit(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == "POST":
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect("hospital:doctor_list")
    else:
        form = DoctorForm(instance=doctor)
    return render(request, 'hospital/doctor_form.html', {'form': form})


@login_required
@role_required('admin')
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    doctor.delete()
    return redirect("hospital:doctor_list")


# =====================================================================
#                    ** ADMIN PATIENT CRUD **
# =====================================================================

@login_required
@role_required('admin')
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'hospital/patient_list.html', {'patients': patients})


@login_required
@role_required('admin')
def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("hospital:patient_list")
    else:
        form = PatientForm()
    return render(request, 'hospital/patient_form.html', {'form': form})


@login_required
@role_required('admin')
def patient_edit(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("hospital:patient_list")
    else:
        form = PatientForm(instance=patient)
    return render(request, 'hospital/patient_form.html', {'form': form})


@login_required
@role_required('admin')
def patient_delete(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    patient.delete()
    return redirect("hospital:patient_list")


# =====================================================================
#                    ** ADMIN APPOINTMENT CRUD **
# =====================================================================

@login_required
@role_required('admin')
def appointment_create(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("hospital:appointments_list")
    else:
        form = AppointmentForm()
    return render(request, 'hospital/appointment_form.html', {'form': form})


@login_required
@role_required('admin')
def appointment_edit(request, pk):
    ap = get_object_or_404(Appointment, pk=pk)
    if request.method == "POST":
        form = AppointmentForm(request.POST, instance=ap)
        if form.is_valid():
            form.save()
            return redirect("hospital:appointments_list")
    else:
        form = AppointmentForm(instance=ap)
    return render(request, 'hospital/appointment_form.html', {'form': form})


@login_required
@role_required('admin')
def appointment_delete(request, pk):
    ap = get_object_or_404(Appointment, pk=pk)
    ap.delete()
    return redirect("hospital:appointments_list")



def update_appointment_status(request, appt_id):
    # doctor = Doctor.objects.get(user=request.user)
    appointment = get_object_or_404(Appointment, id=appt_id)

    # Security: doctor can update only his appointments
    # if appointment.doctor != doctor:
    #     return redirect('hospital:doctor_dashboard')

    if request.method == 'POST':
        new_status = request.POST.get("status")
        appointment.status = new_status
        appointment.save()

    return redirect('hospital:doctor_dashboard')



