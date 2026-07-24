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



class refreshTokenSerializer(serializers.Serializer):
    refresh_token = serializers.CharField()











from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom values
        token["email"] = user.email

        return token







### Note: no need below serializers as we are using JWT for authentication and authorization, so we don't need to validate the email in each punch_in, break_in, break_out, punch_out, and working_hours serializers. The JWT token will handle the authentication and authorization for us.



# class punch_inSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Attendance
#         fields = ['email']

#     def validate(self, data):
#         email = data.get('email')

#         if not register.objects.filter(email=email).exists():
#             raise serializers.ValidationError("Email does not correspond to any registered user.")

#         return data



# class break_inSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Attendance
#         fields = ['email']

#     def validate(self, data):
#         email = data.get('email')

#         if not register.objects.filter(email=email).exists():
#             raise serializers.ValidationError("Email does not correspond to any registered user.")

#         return data


# class break_outSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Attendance
#         fields = ['email']

#     def validate(self, data):
#         email = data.get('email')

#         if not register.objects.filter(email=email).exists():
#             raise serializers.ValidationError("Email does not correspond to any registered user.")

#         return data



# class punch_outSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Attendance
#         fields = ['email']

#     def validate(self, data):
#         email = data.get('email')

#         if not register.objects.filter(email=email).exists():
#             raise serializers.ValidationError("Email does not correspond to any registered user.")

#         return data





# class workingHoursSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Attendance
#         fields = ['email']

#     def validate(self, data):
#         email = data.get('email')

#         if not register.objects.filter(email=email).exists():
#             raise serializers.ValidationError("Email does not correspond to any registered user.")

#         return data