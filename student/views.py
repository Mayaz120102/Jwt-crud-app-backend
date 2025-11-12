from rest_framework import generics, permissions,viewsets
from .models import User
from .serializers import UserRegisterSerializer, UserSerializer
from .models import Student
from .serializers import StudentSerializer
from datetime import datetime

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [permissions.IsAuthenticated]


    def perform_create(self, serializer):
        dept=self.request.data.get('department')[0:2].upper()
        count =Student.objects.filter(department__startswith=dept).count() + 1
        current_year=datetime.now().year
        current_month=datetime.now().month

        if current_month >= 6:
            semester=f"Autumn {current_year}"
        else:
            semester=f"Spring {current_year}"

        student_id =f'{dept}{current_year}{str(count).zfill(3)}'

        print(f'Generated Student ID: {student_id} for Department: {dept}, Year: {current_year}, Semester: {semester}')
        serializer.save(student_id=student_id,semester=semester,serial_no=count)

    
