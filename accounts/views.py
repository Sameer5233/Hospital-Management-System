from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import UserRegisterForm, LoginForm
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('accounts:login')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()

            login(request, user)

            # ---------------------------
            # AUTO CREATE PROFILES
            # ---------------------------
            from hospital.models import Doctor, Patient

            if user.role == 'doctor':
                Doctor.objects.get_or_create(user=user)

            if user.role == 'patient':
                Patient.objects.get_or_create(user=user)

            # ---------------------------
            # REDIRECT BASED ON ROLE
            # ---------------------------
            if user.role == 'admin':
                return redirect('hospital:admin_dashboard')
            elif user.role == 'doctor':
                return redirect('hospital:doctor_dashboard')
            else:
                return redirect('hospital:patient_dashboard')

    else:
        # IMPORTANT: pass request here!
        form = LoginForm(request)

    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    return redirect('accounts:login')
