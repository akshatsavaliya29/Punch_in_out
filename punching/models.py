from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import datetime


# Create your models here.

class register(models.Model):
    employee_id = models.CharField(primary_key=True, max_length=100)
    employee_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    date = models.DateTimeField(default=datetime.now)
    
    def __str__(self):
        return f"Register record for user {self.employee_name} on {self.date}"
    

# class login(models.Model):
#     employee_id = models.AutoField(primary_key=True)
#     employee_name = models.CharField(max_length=100)
#     password = models.CharField(max_length=10)
    
#     def __str__(self):
#         return f"Login record for user {self.employee_name} on {self.date}"
    

class Attendance(models.Model):
    employee_id = models.ForeignKey(register, on_delete=models.CASCADE, to_field='employee_id')
    employee_name = models.CharField(max_length=100)
    date = models.DateTimeField(default=datetime.now)
    punch_in = models.DateTimeField(null=True, blank=True)
    punch_out = models.DateTimeField(null=True, blank=True)
    break_in = models.DateTimeField(null=True, blank=True)
    break_out = models.DateTimeField(null=True, blank=True)
    working_hours = models.DurationField(null=True, blank=True)

    
    def __str__(self):
        return f"Attendance record for user {self.employee_name} on {self.date}"
    


