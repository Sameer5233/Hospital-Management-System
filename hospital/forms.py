from accounts.models import User
from django import forms
from .models import Appointment, Doctor, Patient
import datetime


class AppointmentForm(forms.ModelForm):
    patient = forms.ModelChoiceField(
        queryset=Patient.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        empty_label="Select Patient"  
    )

    doctor = forms.ModelChoiceField(
        queryset=Doctor.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        empty_label="Select Doctor"  
    )

    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'date', 'time', 'status']
        widgets = {
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_date(self):
        d = self.cleaned_data.get('date')
        if d < datetime.date.today():
            raise forms.ValidationError('Date must be today or later')
        return d



# Predefined choices for department and specialization
DEPARTMENT_CHOICES = [
    ('Cardiology', 'Cardiology'),
    ('Neurology', 'Neurology'),
    ('Pediatrics', 'Pediatrics'),
    ('Orthopedics', 'Orthopedics'),
    ('General Medicine', 'General Medicine'),
]

SPECIALIZATION_CHOICES = [
    ('Heart Specialist', 'Heart Specialist'),
    ('Brain Specialist', 'Brain Specialist'),
    ('Child Specialist', 'Child Specialist'),
    ('Bone Specialist', 'Bone Specialist'),
    ('General Physician', 'General Physician'),
]

class DoctorForm(forms.ModelForm):
    user = forms.ModelChoiceField(
        queryset=User.objects.filter(role='doctor'),
        widget=forms.Select(attrs={'class': 'form-control'}),
        label='Select User'
    )

    department = forms.ChoiceField(
        choices=[('', 'Select Department')] + list(DEPARTMENT_CHOICES),
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True
    )

    specialization = forms.ChoiceField(
        choices=[('', 'Select Specialization')] + list(SPECIALIZATION_CHOICES),
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True
    )

    class Meta:
        model = Doctor
        fields = ['user','full_name', 'department', 'specialization', 'phone', 'address']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'department': forms.Select(attrs={'class': 'form-control'}, choices=[('', 'Select Department')] + list(DEPARTMENT_CHOICES)),
            'specialization': forms.Select(attrs={'class': 'form-control'}, choices=[('', 'Select Specialization')] + list(SPECIALIZATION_CHOICES)),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
        }





class PatientForm(forms.ModelForm):

    gender = forms.ChoiceField(
        choices=[('', 'Select Gender')] + list(Patient.GENDER_CHOICES),
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True
    )
    blood_group = forms.ChoiceField(
        choices=[('', 'Select Blood Group')] + list(Patient.BLOOD_GROUP_CHOICES),
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=True
    )
    class Meta:
        model = Patient
        fields = ['user','full_name', 'age', 'gender', 'blood_group', 'phone', 'address']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'gender': forms.Select(attrs={'class': 'form-control'}, choices=[('', 'Select Gender')] + list(Patient.GENDER_CHOICES)),
            'blood_group': forms.Select(attrs={'class': 'form-control'}, choices=[('', 'Select Blood Group')] + list(Patient.BLOOD_GROUP_CHOICES)),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
        }
       
        