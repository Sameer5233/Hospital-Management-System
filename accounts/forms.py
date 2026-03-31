
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'role', 'password1', 'password2']
            # Remove Django's default help texts
        help_texts = {
            'username': '',
            'password1': '',
            'password2': '',
        }

            # Remove help text completely from all fields
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.help_text = ''

  

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Email already used')
        return email



class LoginForm(AuthenticationForm):
    ROLE_CHOICES = [
        ('', 'Select Role'),  # Placeholder
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
        
    ]

    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        required=True,
        error_messages={'required': 'Please select a role'}
    )

    # This method is called after username/password validation
    def confirm_login_allowed(self, user):
        selected_role = self.cleaned_data.get('role')
        if not selected_role:
            raise forms.ValidationError("Please select a role", code='invalid_role')
        if user.role != selected_role:
            raise forms.ValidationError(
                "Invalid role for this user. Please select the correct role.",
                code='invalid_role'
            )

