from rest_framework import serializers
from .models import User
from datetime import datetime

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'email', 'full_name', 'password']
        read_only_fields = ['id']

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            full_name=validated_data['full_name'],
            password=validated_data['password']
        )
        return user


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'full_name']
        read_only_fields = ['id', 'email', 'full_name']

from .models import Student

class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = ['id', 'name',  'department', 'student_id', 'serial_no', 'semester']
        read_only_fields = ['student_id', 'semester', 'serial_no']


    def update(self, instance, validated_data):
        dept = validated_data.get('department')
        dept_prefix = dept[0:2].upper() if dept else instance.department[0:2].upper()
        current_year = datetime.now().year
        current_month = datetime.now().month
        count = Student.objects.filter(department=dept).count()+1
        if current_month >= 6:
            semester = f"Autumn {current_year}"
        else:
            semester = f"Spring {current_year}"
        student_id = f'{dept_prefix}{current_year}{str(count).zfill(3)}'
        validated_data['student_id'] = student_id
        validated_data['semester'] = semester
        validated_data['serial_no'] = count

        return super().update(instance, validated_data)