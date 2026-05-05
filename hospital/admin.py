from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Doctor, Patient, Appointment, Service, DoctorAvailability



@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['user', 'age', 'contact', 'created_at']
    search_fields = ['user__username', 'user__email']

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient_name', 'doctor', 'appointment_date', 'status']
    list_filter = ['status', 'appointment_date', 'doctor__specialization']
    search_fields = ['patient_name', 'doctor__name']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']   


class DoctorAvailabilityInline(admin.TabularInline):
    model = DoctorAvailability
    extra = 1

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'contact', 'email')
    list_filter = ('specialization',)
    inlines = [DoctorAvailabilityInline]  

admin.site.register(DoctorAvailability)



