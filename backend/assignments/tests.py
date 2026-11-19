from django.test import TestCase
from rest_framework.test import APIRequestFactory, force_authenticate, APIClient
from rest_framework.reverse import reverse
from .models import Assignment
from users.models import User
from classes.models import ModelClass
from assignments_students.models import AssignmentsStudents
from .views import AssignmentViewSet
from datetime import datetime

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
            password = "student_password123", grad_year=2028
        )
        
        self.sample_teacher = User.objects.create_user(
            username="John Teacher", email = "john_teacher@example.com", user_type = 1, 
            password = "teacher_password123", grad_year=None
        )
        
        self.sample_admin = User.objects.create_superuser(
            username="John Admin", email = "john_admin@example.com", user_type = 1, 
            password = "admin_password123", grad_year=None
        )
        
        self.sample_class = ModelClass.objects.create(
            name = "John Class", class_code="JOHNCODE", teacher=self.sample_teacher
        )
        
        self.sample_assignment = Assignment.objects.create(
            name = "Supabase Final Project", description="Test Description blahblahblah",
            creator = self.sample_teacher, class_id = self.sample_class,
            repository_link = "https://github.com/Edward-Mercado/django-mini-project-backend/tree/main", due_date = datetime(2028, 7, 27, 8, 25)
        )
        
        self.sample_student.classes_in.set([self.sample_class])
        
    def test_gets(self):
        request = self.factory.get(reverse('assignments-detail', args=[self.sample_assignment.pk]))
        force_authenticate(request, user=self.sample_student)
        response_student = self.view(request, pk=self.sample_assignment.pk)
        
        force_authenticate(request, user=self.sample_teacher)
        response_teacher = self.view(request, pk=self.sample_assignment.pk)    
        
        force_authenticate(request, user=self.sample_admin)
        response_admin = self.view(request, pk=self.sample_assignment.pk)
        
        self.assertEqual(response_student.status_code, 200)
        self.assertEqual(response_teacher.status_code, 200)
        self.assertEqual(response_admin.status_code, 200)
        
    def test_patches(self):
        request = self.factory.