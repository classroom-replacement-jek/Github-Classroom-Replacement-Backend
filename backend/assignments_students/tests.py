from django.test import TestCase
from rest_framework.test import APIRequestFactory, force_authenticate, APIClient
from rest_framework.reverse import reverse
from assignments.models import Assignment
from .models import AssignmentsStudents
from users.models import User
from .views import AssignmentsStudentsView
from classes.models import ModelClass
from datetime import datetime
from django.utils import timezone

# Create your tests here.

class AssignmentsStudentsTests(TestCase):
    def setUp(self):
        self.factory = APIRequestFactory()
        self.client = APIClient()
        self.view = AssignmentsStudentsView.as_view(actions={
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
            username="John Admin", email = "john_admin@example.com", user_type = 2, 
            password = "admin_password123", grad_year=None
        )
        
        self.sample_class = ModelClass.objects.create(
            name = "John Class", class_code="JOHNCODE", teacher=self.sample_teacher
        )
        
        self.sample_assignment = Assignment.objects.create(
            name = "Supabase Final Project", description="Test Description blahblahblah",
            creator = self.sample_teacher, class_id = self.sample_class,
            repository_link = "https://github.com/Edward-Mercado/django-mini-project-backend/tree/main", due_date = timezone.make_aware(datetime(2028, 7, 27, 8, 25))
        )
        
        self.sample_student.classes_in.set([self.sample_class])
        
        self.assignments_students_link = AssignmentsStudents.objects.create(
            student = self.sample_student,
            assignment = self.sample_assignment,
            status = 0
        )
        
    def test_gets(self):
        request = self.factory.get(reverse('assignments-students-detail', args=[self.assignments_students_link.pk]),)
        
        force_authenticate(request, user=self.sample_student)
        response_student = self.view(request, pk=self.assignments_students_link.pk)    
        
        force_authenticate(request, user=self.sample_teacher)
        response_teacher = self.view(request, pk=self.assignments_students_link.pk)    
        
        force_authenticate(request, user=self.sample_student)
        response_admin = self.view(request, pk=self.assignments_students_link.pk)    
        
        self.assertEqual(response_student.status_code, 200)
        self.assertEqual(response_teacher.status_code, 200)
        self.assertEqual(response_admin.status_code, 200)
        
    def test_get_alls(self):
        request = self.factory.get(reverse('assignments-students-list', args=[self.assignments_students_link.pk]),)
        
        force_authenticate(request, user=self.sample_student)
        response_student = self.view(request, pk=self.assignments_students_link.pk)    
        
        force_authenticate(request, user=self.sample_teacher)
        response_teacher = self.view(request, pk=self.assignments_students_link.pk)    
        
        force_authenticate(request, user=self.sample_student)
        response_admin = self.view(request, pk=self.assignments_students_link.pk)    
        
        self.assertEqual(response_student.status_code, 200)
        self.assertEqual(response_teacher.status_code, 200)
        self.assertEqual(response_admin.status_code, 200)
        
    def test_patches(self):
        request = self.factory.patch(reverse('assignments-students-detail', args=[self.assignments_students_link.pk]),
        {'status': 1},
        format='json')
                
        force_authenticate(request, user=self.sample_student)
        response_student = self.view(request, pk=self.assignments_students_link.pk)    
                
        force_authenticate(request, user=self.sample_teacher)
        response_teacher = self.view(request, pk=self.assignments_students_link.pk)    
                
        force_authenticate(request, user=self.sample_student)
        response_admin = self.view(request, pk=self.assignments_students_link.pk)    
                
        self.assertEqual(response_student.status_code, 200)
        self.assertEqual(response_teacher.status_code, 200)
        self.assertEqual(response_admin.status_code, 200)    
        
    def test_puts(self):
        request = self.factory.put(reverse('assignments-students-detail', args=[self.assignments_students_link.pk]),
        {
            'student': self.sample_student.id,
            'assignment': self.sample_assignment.id,
            'status': 1
        },
        format='json')
        
        force_authenticate(request, user=self.sample_student)
        response_admin = self.view(request, pk=self.assignments_students_link.pk)    
        
        self.assertEqual(response_admin.status_code, 403)    
        
    def test_deletes(self):
        request = self.factory.delete(reverse('assignments-students-detail', args=[self.assignments_students_link.pk,]),)
                
        force_authenticate(request, user=self.sample_student)
        response_student = self.view(request, pk=self.assignments_students_link.pk)
                        
        force_authenticate(request, user=self.sample_teacher)
        response_teacher = self.view(request, pk=self.assignments_students_link.pk)
                
        self.assertEqual(int(response_student.status_code < 220), 0)
        self.assertEqual(int(response_teacher.status_code > 220), 0)
        
    def test_posts(self):
        self.client.force_authenticate(user=self.sample_student)
        response_student = self.client.post(reverse('assignments-students-list'),
            {
                'student': self.sample_student.id,
                'assignment': self.sample_assignment.id,
                'status': 0
            },
            format='json')
        
        self.client.force_authenticate(user=self.sample_teacher)
        response_teacher = self.client.post(reverse('assignments-students-list'),
            {
                'student': self.sample_student.id,
                'assignment': self.sample_assignment.id,
                'status': 0
            },
            format='json')
        
        self.client.force_authenticate(user=self.sample_admin)
        response_admin = self.client.post(reverse('assignments-students-list'),
            {
                'student': self.sample_student.id,
                'assignment': self.sample_student.id,
                'status': 0
            },
            format='json')
        
        self.assertEqual(response_student.status_code, 403) 
        self.assertEqual(response_teacher.status_code, 201) 
        self.assertEqual(response_admin.status_code, 201)    

# python3 manage.py test assignments_students