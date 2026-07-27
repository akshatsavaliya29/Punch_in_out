from datetime import datetime, time
from urllib import request

#from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from .serializers import loginSerializer, registerSerializer, refreshTokenSerializer, MyTokenObtainPairSerializer
from rest_framework.response import Response
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User
from .models import register, Attendance
from rest_framework.permissions import AllowAny, IsAuthenticated
from datetime import timedelta
from drf_spectacular.utils import extend_schema

# Create your views here.


class registerAPIView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Register Employee",
        description="Register a new employee and create a Django user.",
        request=registerSerializer,
        responses={
            201: registerSerializer,
            400: None,
        },
        tags=["Authentication"]
    )

    def post(self, request):
        serializer = registerSerializer(data=request.data)

        # serializer.is_valid(raise_exception=True)
        if serializer.is_valid():
            # employee_name = serializer.validated_data['employee_name']
            # password = serializer.validated_data['password']

            employee = serializer.save()

            try:
                User.objects.create_user(username=employee.employee_name, password=employee.password, email=employee.email)

            except Exception as e:
                return Response({'message': 'Error creating user'}, status=status.HTTP_400_BAD_REQUEST)

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class loginAPIView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        summary="Login Employee",
        description="Authenticate an employee and return JWT tokens.",
        request=loginSerializer,
        responses={
            200: None,
            400: None,
            401: None,
        },
        tags=["Authentication"]
    )
    def post(self, request):
        serializer = loginSerializer(data=request.data)

        if serializer.is_valid():
            employee_id = serializer.validated_data['employee_id']
            employee_name = serializer.validated_data['employee_name']
            password = serializer.validated_data['password']

            user = authenticate( username=employee_name, password=password)
            if user is not None and register.objects.filter(employee_id=employee_id, employee_name=employee_name).exists():
                
                if user is not None:
                    refresh = MyTokenObtainPairSerializer.get_token(user)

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
    permission_classes = [IsAuthenticated]

    @extend_schema(
        summary="Punch In",
        description="Record the punch-in time for an authenticated employee.",
        request=None,
        responses={
            201: None,
            400: None,
        },
        tags=["Attendance"]
    )
    
    def post(self, request):
        # jwt_headers = request.headers.get('Authorization')
        # email = decrypt_jwt_token(jwt_headers)
        # serializer = punch_inSerializer(data=request.data)

        # if serializer.is_valid():

        email = request.user.email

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
        
        name = User.objects.get(email=email).username

        attendance = Attendance.objects.create(
            employee_name=name,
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

    # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class punch_inAPIView(APIView):

#     def patch(self, request):
#         serializer = punch_inSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class break_inAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        summary="Break In",
        description="Record the break-in time for an authenticated employee.",
        request=None,
        responses={
            200: None,
            400: None,
        },
        tags=["Attendance"]
    )
    def post(self, request):
        # serializer = break_inSerializer(data=request.data)

        # if serializer.is_valid():

        email = request.user.email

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
        
        # if employee.break_in is not None:
        #     return Response(
        #         {'message': 'Already on break today'},
        #         status=status.HTTP_400_BAD_REQUEST
        #     ) 

        if len(employee.break_in) > len(employee.break_out):
            return Response(
                {'message': 'Already on break today'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        employee.break_in.append(datetime.now())
        employee.save()

        # employee.break_in = datetime.now()
        # employee.save()

        return Response(
            {
                'message': 'Break in successful',
                'break_in': employee.break_in
            },
            status=status.HTTP_200_OK
        )
       
    # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class break_outAPIView(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(
        summary="Break Out",
        description="Record the break-out time for an authenticated employee.",
        request=None,
        responses={
            200: None,
            400: None,
        },
        tags=["Attendance"]
    )
    def post(self, request):

        # serializer = break_outSerializer(data=request.data)
        
        # if serializer.is_valid():

            email = request.user.email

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
                    {'message': 'Already punched out today!!!'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # if employee.break_out is not None:
            #     return Response(
            #         {'message': 'Already break out today'},
            #         status=status.HTTP_400_BAD_REQUEST
            #     )
            if len(employee.break_in) == 0:
                return Response(
                    {'message': 'No break is running currently.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            if len(employee.break_in) == len(employee.break_out):
                return Response(
                    {'message': 'No active break.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            employee.break_out.append(datetime.now())
            employee.save()

            return Response(
                {
                    'message': 'Break out successful',
                    'break_out': employee.break_out
                },
                status=status.HTTP_200_OK
            )

        # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    



class punch_outAPIView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        summary="Punch Out",
        description="Record the punch-out time for an authenticated employee.",
        request=None,
        responses={
            200: None,
            400: None,
        },
        tags=["Attendance"]
    )

    def post(self, request):
        # serializer = punch_outSerializer(data=request.data)

        # if serializer.is_valid():

        email = request.user.email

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
        
        if len(employee.break_in) > len(employee.break_out):
            return Response(
                {'message': 'Cannot punch out while on break'},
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

    # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        email = request.data.email

        try:
            employee = register.objects.get(email=email)

        except register.DoesNotExist:
            return Response(
                {'message': 'Employee not registered'},
                status=status.HTTP_400_BAD_REQUEST
            )

        today = datetime.now().date()
        try:
            attendance = Attendance.objects.get(
                employee_id=employee,
                email=email,
                date__date=today
            )

        except Attendance.DoesNotExist:
            return Response(
                {'message': 'No punch in record found for today'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if attendance.punch_in and attendance.punch_out:
            attendance.working_hours = calculate_working_hours(attendance.punch_in, attendance.punch_out, attendance.break_in, attendance.break_out)
            attendance.save()
        
        total_seconds = int(attendance.working_hours.total_seconds())

        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        working_hours = f"{hours:02}:{minutes:02}:{seconds:02}"
        

        return Response(
            {
                "message": "Working hours calculated successfully",
                "working_hours": working_hours
            },
            status=status.HTTP_200_OK
        )
    



class refresh_tokenAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    @extend_schema(
        summary="Refresh Token",
        description="Generate a new access token using a valid refresh token.",
        request=refreshTokenSerializer,
        responses={
            200: None,
            400: None,
        },
        tags=["Authentication"]
    )
    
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
    

def calculate_working_hours(punch_in, punch_out, break_in, break_out):
    total_break = timedelta()

    for break_in, break_out in zip(break_in, break_out):
        total_break += (break_out - break_in)
                        
    working_duration = punch_out - punch_in - total_break

    return (working_duration)









# class working_hoursAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         email = request.data.get('email')
        
#         try:
#             employee = register.objects.get(email=email)
            
#         except register.DoesNotExist:
#             return Response(
#                 {'message': 'Employee not registered'},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         today = datetime.now().date()
#         try:
#             attendance = Attendance.objects.get(
#                 employee_id=employee,
#                 email=email,
#                 date__date=today
#             )

#         except Attendance.DoesNotExist:
#             return Response(
#                 {'message': 'No punch in record found for today'},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         if attendance.punch_in and attendance.punch_out:
#             attendance.working_hours = calculate_working_hours(attendance.punch_in, attendance.punch_out, attendance.break_in, attendance.break_out)
#             attendance.save()
        
#         total_seconds = int(attendance.working_hours.total_seconds())

#         hours = total_seconds // 3600
#         minutes = (total_seconds % 3600) // 60
#         seconds = total_seconds % 60

#         working_hours = f"{hours:02}:{minutes:02}:{seconds:02}"
        

#         return Response(
#             {
#                 "message": "Working hours calculated successfully",
#                 "working_hours": working_hours
#             },
#             status=status.HTTP_200_OK
#         )