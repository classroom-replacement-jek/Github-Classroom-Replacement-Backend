from django.test import TestCase
from rest_framework.test import APIRequestFactory, force_authenticate, APIClient
from rest_framework.reverse import reverse
from .models import Assignment
from users.models import User
from classes.models import ModelClass
from assignments_students.models import AssignmentsStudents
from .views import AssignmentViewSet

# Create your tests here.

class AssignmentsTests(TestCase):
    def setUp(self):
        self.factory = APIRequestFactory()
        self.client = APIClient()
        self.view = AssignmentViewSet.as_view(actions={
            'get': 'retrieve',
            'put': 'update',
            'patch': 'partial_update',
            'delete': 'destroy',
        })
        
        self.sample_student = User.objects.create_user(
            username="John Student", email = "john_student@example.com", user_type = 0, 
            password = "student_password123", classes_in = []
        )
        
        self.sample_teacher = User.objects.create_user(
            username="John Teacher", email = "john_teacher@example.com", user_type = 1, 
            password = "teacher_password123", classes_in = []
        )
        
        self.sample_admin = User.objects.create_superuser(
            username="John Admin", email = "john_admin@example.com", user_type = 1, 
            password = "admin_password123", classes_in = []
        )
        
        self.sample_class = ModelClass.objects.create(
            name = "John Class", class_code="JOHNCODE", teacher=self.sample_teacher
        )
        
        self.sample_student.classes_in.set([self.sample_class])