from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import datetime
from uuid import uuid4
from django.contrib.postgres.fields import ArrayField

# Create your models here.

class register(models.Model):
    employee_id = models.UUIDField(primary_key=True, unique=True, default=uuid4)
    employee_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    date = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return f"Register record for user {self.employee_name} on {self.date}"



class Attendance(models.Model):
    employee_id = models.ForeignKey(register, on_delete=models.CASCADE, to_field='employee_id', related_name='attendance')
    employee_name = models.CharField(max_length=100, default="Unknown")
    email = models.EmailField()
    date = models.DateTimeField(default=datetime.now)
    punch_in = models.DateTimeField(null=True, blank=True)
    punch_out = models.DateTimeField(null=True, blank=True)
    break_in = ArrayField(models.DateTimeField(), null=True, blank=True, default=list)
    break_out = ArrayField(models.DateTimeField(), null=True, blank=True, default=list)
    working_hours = models.DurationField(null=True, blank=True)

    
    def __str__(self):
        return f"Attendance record for user {self.employee_name} on {self.date}"