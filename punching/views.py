from urllib import request

from django.shortcuts import render
from rest_framework.views import APIView, Response

from rest_framework import status
from .models import Attendance
from .serializers import AttendanceSerializer, loginSerializer, registerSerializer

# Create your views here.


class registerAPIView(APIView):

    def post(self, request):
        serializer = registerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class loginAPIView(APIView):
    
    def post(self, request):
        serializer = loginSerializer(data=request.data)

        if serializer.is_valid():
            employee_name = serializer.validated_data['employee_name']
            password = serializer.validated_data['password']

            try:
                attendance_record = Attendance.objects.get(employee_name=employee_name, password=password)
                return Response({'message': 'Login successful'})
            
            except Attendance.DoesNotExist:
                return Response({'message': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class AttendanceAPIView(APIView):

    def get(self):
        attendance_records = Attendance.objects.all()
        serializer = AttendanceSerializer(attendance_records, many=True)
        return Response(serializer.data)
    

    def post(self, request):
        serializer = AttendanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    def delete(self, pk):
        try:
            attendance_record = Attendance.objects.get(pk=pk)
        except Attendance.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

        attendance_record.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)