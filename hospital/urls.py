from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.home, name='home'),
    path('patient/register/', views.patient_register, name='patient_register'),
    path('patient/login/', views.patient_login, name='patient_login'),
    path('admin/login/', views.admin_login, name='admin_login'),
    path('register/', views.patient_register, name='register'), 
    path('dashboard/', views.dashboard, name='dashboard'),
    path('doctors/', views.doctors_list, name='doctors'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    path('book-appointment/<int:doctor_id>/', views.book_appointment, name='book_appointment_doctor'),
    path('appointment/<int:appointment_id>/', views.appointment_details, name='appointment_details'),
    path('logout/', LogoutView.as_view(), name='logout')
]