from rest_framework import serializers
from .models import Attendance, register 



class registerSerializer(serializers.ModelSerializer):
    class Meta:
        model = register
        fields = "__all__"



class loginSerializer(serializers.Serializer):

    employee_id = serializers.CharField()
    employee_name = serializers.CharField()
    password = serializers.CharField(write_only=True)


class punch_inSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['email']

    def validate(self, data):
        email = data.get('email')

        if not register.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email does not correspond to any registered user.")

        return data



class break_inSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['email']

    def validate(self, data):
        email = data.get('email')

        if not register.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email does not correspond to any registered user.")

        return data


class break_outSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['email']

    def validate(self, data):
        email = data.get('email')

        if not register.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email does not correspond to any registered user.")

        return data



class punch_outSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['email']

    def validate(self, data):
        email = data.get('email')

        if not register.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email does not correspond to any registered user.")

        return data


class refreshTokenSerializer(serializers.Serializer):
    refresh_token = serializers.CharField()



class workingHoursSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['email']

    def validate(self, data):
        email = data.get('email')

        if not register.objects.filter(email=email).exists():
            raise serializers.ValidationError("Email does not correspond to any registered user.")

        return data