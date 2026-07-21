from datetime import datetime
from urllib import request

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
# from .models import Attendance
from .serializers import break_inSerializer, break_outSerializer, loginSerializer, punch_inSerializer, punch_outSerializer, registerSerializer
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from .models import register, Attendance

# Create your views here.


class registerAPIView(APIView):

    def post(self, request):
        serializer = registerSerializer(data=request.data)

        if serializer.is_valid():
            employee_name = serializer.validated_data['employee_name']
            password = serializer.validated_data['password']

            serializer.save()

            User.objects.create_user(username=employee_name, password=password)

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class loginAPIView(APIView):
    
    def post(self, request):
        serializer = loginSerializer(data=request.data)

        if serializer.is_valid():
            employee_name = serializer.validated_data['employee_name']
            password = serializer.validated_data['password']

            user = authenticate(username=employee_name, password=password)

            if user is not None:
                refresh = RefreshToken.for_user(user)

                return Response(
                    {
                        'message': 'Login successful', 
                        'refresh_token': str(refresh), 
                        'access_token': str(refresh.access_token)
                    },
                    status=status.HTTP_200_OK,
                )
            
            return Response({'message': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


            # try:
            #     attendance_record = Attendance.objects.get(employee_name=employee_name, password=password)
            #     return Response({'message': 'Login successful'})
            
            # except Attendance.DoesNotExist:
            #     return Response({'message': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class punch_inAPIView(APIView):

    def post(self, request):
        serializer = punch_inSerializer(data=request.data)

        if serializer.is_valid():

            employee_id = serializer.validated_data['employee_id']
            employee_name = serializer.validated_data['employee_name']
            

            serializer.save()

            try:
                register.objects.get(employee_id=employee_id, employee_name=employee_name)

            except register.DoesNotExist:
                return Response({'message': 'Employee not registered'}, status=status.HTTP_400_BAD_REQUEST)
            
            today = datetime.now().date()

            attendance = Attendance.objects.filter(employee_id=employee_id, employee_name=employee_name, date__date=today).first()

            if attendance:
                return Response({'message': 'Already punched in today'}, status=status.HTTP_400_BAD_REQUEST)
            
            attendance = Attendance.objects.create(employee_id=employee_id, employee_name=employee_name, punch_in=datetime.now())

            return Response({'message': 'Punch in successful'}, status=status.HTTP_201_CREATED)
           
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class punch_outAPIView(APIView):

    def post(self, request):
        serializer = punch_outSerializer(data=request.data)
        if serializer.is_valid():
            employee_id = serializer.validated_data['employee_id']
            employee_name = serializer.validated_data['employee_name']
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class break_inAPIView(APIView):

    def post(self, request):
        serializer = break_inSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class break_outAPIView(APIView):

    def post(self, request):
        serializer = break_outSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)