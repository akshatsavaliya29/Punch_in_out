from rest_framework import serializers
from .models import Attendance, register 



class registerSerializer(serializers.ModelSerializer):
    class Meta:
        model = register
        fields = '__all__'


class loginSerializer(serializers.Serializer):

    employee_name = serializers.CharField()
    password = serializers.CharField(write_only=True)


class punch_inSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['employee_id', 'employee_name']


class punch_outSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['employee_id', 'employee_name']


class break_inSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['employee_id', 'employee_name']


class break_outSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['employee_id', 'employee_name']