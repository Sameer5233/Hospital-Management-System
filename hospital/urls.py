from django.urls import path
from . import views

app_name = 'hospital'  # important for namespacing

urlpatterns = [
    # ---------------- ADMIN DASHBOARD ----------------
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),

    # ---------------- DOCTOR CRUD ----------------
    path('admin/doctors/', views.doctor_list, name='doctor_list'),
    path('admin/doctors/create/', views.doctor_create, name='doctor_create'),
    path('admin/doctors/<int:pk>/edit/', views.doctor_edit, name='doctor_edit'),
    path('admin/doctors/<int:pk>/delete/', views.doctor_delete, name='doctor_delete'),

    # ---------------- PATIENT CRUD ----------------
    path('admin/patients/', views.patient_list, name='patient_list'),
    path('admin/patients/create/', views.patient_create, name='patient_create'),
    path('admin/patients/<int:pk>/edit/', views.patient_edit, name='patient_edit'),
    path('admin/patients/<int:pk>/delete/', views.patient_delete, name='patient_delete'),

    # ---------------- APPOINTMENT CRUD ----------------
    path('admin/appointments/', views.appointments_list, name='appointments_list'),
    path('admin/appointments/create/', views.appointment_create, name='appointment_create'),
    path('admin/appointments/edit/<int:pk>/', views.appointment_edit, name='appointment_edit'),
    path('admin/appointments/delete/<int:pk>/', views.appointment_delete, name='appointment_delete'),
    
    # ---------------- DOCTOR DASHBOARD ----------------
    path('doctor/dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    # path('doctor/appointments/<int:pk>/status/<str:status>/', views.doctor_change_status, name='doctor_change_status'),
    path('doctor/appointment/update/<int:appt_id>/',views.update_appointment_status, name='update_appointment_status'),

    


    # ---------------- PATIENT DASHBOARD ----------------
    path('patient/dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('patient/appointments/create/', views.create_appointment, name='create_appointment'),
    path('patient/appointments/', views.appointments_list, name='appointments_list'),

  

    
   


]
