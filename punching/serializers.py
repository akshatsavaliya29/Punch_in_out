from rest_framework import serializers
from .models import Attendance, register 



class registerSerializer(serializers.ModelSerializer):
    class Meta:
        model = register
        fields = '__all__'


class loginSerializer(serializers.ModelSerializer):

    employee_name = serializers.CharField()
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Attendance
        fields = ['employee_name', 'password']

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = '__all__'

