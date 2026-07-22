from datetime import datetime
from urllib import request

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from .serializers import break_inSerializer, break_outSerializer, loginSerializer, punch_inSerializer, punch_outSerializer, registerSerializer, refreshTokenSerializer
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

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class punch_inAPIView(APIView):

    def post(self, request):
        serializer = punch_inSerializer(data=request.data)

        if serializer.is_valid():

            email = serializer.validated_data['email']

            try:
                employee = register.objects.get(email=email)

            except register.DoesNotExist:
                return Response(
                    {'message': 'Employee not registered'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            today = datetime.now().date()

            if  Attendance.objects.filter(
                email=email,
                date__date=today
            ).exists():
                return Response(
                    {'message': 'Already punched in today'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            attendance = Attendance.objects.create(
                employee_id=employee,
                email=email,
                punch_in=datetime.now()
            )

            return Response(
                {
                    'message': 'Punch in successful',
                    'punch_in': attendance.punch_in
                },
                status=status.HTTP_201_CREATED
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

# class punch_inAPIView(APIView):

#     def patch(self, request):
#         serializer = punch_inSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class break_inAPIView(APIView):

    def post(self, request):
        serializer = break_inSerializer(data=request.data)

        if serializer.is_valid():

            email = serializer.validated_data['email']

            try:
                employee = register.objects.get(email=email)

            except register.DoesNotExist:
                return Response(
                    {'message': 'Employee not registered'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            today = datetime.now().date()

            try:
                employee = Attendance.objects.get(
                    employee_id=employee,
                    email=email,
                    date__date=today
                )

            except Attendance.DoesNotExist:
                return Response(
                    {'message': 'No punch in record found for today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if employee.punch_out is not None:
                return Response(
                    {'message': 'Already punched out today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if employee.break_in is not None:
                return Response(
                    {'message': 'Already on break today'},
                    status=status.HTTP_400_BAD_REQUEST
                )  

            employee.break_in = datetime.now()
            employee.save()

            return Response(
                {
                    'message': 'Break in successful',
                    'break_in': employee.break_in
                },
                status=status.HTTP_200_OK
            )
        

            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class break_outAPIView(APIView):

    def post(self, request):
        serializer = break_outSerializer(data=request.data)
        
        if serializer.is_valid():

            email = serializer.validated_data['email']

            try:
                employee = register.objects.get(email=email)

            except register.DoesNotExist:
                return Response(
                    {'message': 'Employee not registered'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            today = datetime.now().date()
            
            try:
                employee = Attendance.objects.get(
                    employee_id=employee,
                    email=email,
                    date__date=today
                )

            except Attendance.DoesNotExist:
                return Response(
                    {'message': 'No punch in record found for today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if employee.break_in is None:
                return Response(
                    {'message': 'No break in record found for today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if employee.punch_out is not None:
                return Response(
                    {'message': 'Already punched out today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if employee.break_out is not None:
                return Response(
                    {'message': 'Already break out today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            employee.break_out = datetime.now()
            employee.save()

            return Response(
                {
                    'message': 'Break out successful',
                    'break_out': employee.break_out
                },
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    




class punch_outAPIView(APIView):

    def post(self, request):
        serializer = punch_outSerializer(data=request.data)

        if serializer.is_valid():

            email = serializer.validated_data['email']

            try:
                employee = register.objects.get(email=email)

            except register.DoesNotExist:
                return Response(
                    {'message': 'Employee not registered'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            today = datetime.now().date()
            
            try:
                employee = Attendance.objects.get(
                    employee_id=employee,
                    email=email,
                    date__date=today
                )

            except Attendance.DoesNotExist:
                return Response(
                    {'message': 'No punch in record found for today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            if employee.punch_out is not None:  
                return Response(
                    {'message': 'Already punched out today'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            employee.punch_out = datetime.now()
            employee.save()

            return Response(
                {
                    'message': 'Punch out successful',
                    'punch_out': employee.punch_out
                },
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    



class refresh_tokenAPIView(APIView):
    
    def post(self, request):
        serializer = refreshTokenSerializer(data=request.data)

        if serializer.is_valid():
            refresh_token = serializer.validated_data['refresh_token']

            try:
                refresh = RefreshToken(refresh_token)
                access_token = str(refresh.access_token)

                return Response(
                    {
                        'access_token': access_token
                    },
                    status=status.HTTP_200_OK
                )

            except Exception as e:
                return Response(
                    {'message': 'Invalid refresh token'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)