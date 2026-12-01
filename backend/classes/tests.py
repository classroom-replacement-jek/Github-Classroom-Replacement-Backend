from django.test import TestCase
from rest_framework.test import APIRequestFactory, force_authenticate, APIClient
from rest_framework.reverse import reverse
from .models import ModelClass
from users.models import User
from .views import ClassViewSet

class TestClassModel(TestCase):
    def setUp(self):
        self.factory = APIRequestFactory()
        self.client = APIClient()
        self.view = ClassViewSet.as_view(actions={
            'post': 'create',
            'get': 'list',
            'put': 'update',
            'patch': 'partial_update',
            'delete': 'destroy',
        })

        self.sample_admin = User.objects.create_user(
            username='testAdmin',
            password='yea',
            email='testadmin@gmail.com',
            user_type=2,
            grad_year=2028,
        )
        self.sample_teacher = User.objects.create_user(
            username='testTeacher',
            password='123456',
            email='teacher@gmail.com',
            user_type=1,
        )
        self.sample_student = User.objects.create_user(
            username='testStudent',
            password='qwerty',
            email='student@gmail.com',
            grad_year=2029,
        )
        self.sample_class = ModelClass.objects.create(
            name='APCSP PD8',
            teacher = self.sample_teacher,
            class_code = 'AAAAEEEE'
        )
        self.sample_student.classes_in.set([self.sample_class])


    def test_gets(self):
        request = self.factory.get(reverse('classes-list'))
        force_authenticate(request, user=self.sample_student)
        response_student = self.view(request, pk=self.sample_student.classes_in)

        force_authenticate(request, user=self.sample_teacher)
        response_teacher = self.view(request, pk=self.sample_teacher.classes_owned)

        force_authenticate(request, user=self.sample_admin)
        response_admin = self.view(request)

        self.assertEqual(response_student.status_code, 200)
        self.assertEqual(response_teacher.status_code, 200)
        self.assertEqual(response_admin.status_code, 200)

    def test_posts(self):
        self.client.force_authenticate(user=self.sample_student)
        response_student = self.client.post(reverse('classes-list'),{
            'name': 'ABC PD1',
            'teacher':self.sample_teacher,
            'class_code': 'ABCDEFGH'
        })

        
        self.client.force_authenticate(user=self.sample_teacher)
        response_teacher = self.client.post(reverse('classes-list'),{
            'name': 'ABC PD1',
            'teacher':self.sample_teacher,
            'class_code': 'ABCDEFGH'
        })

        self.client.force_authenticate(user=self.sample_admin)
        response_admin = self.client.post(reverse('classes-list'),{
            'name': 'ABC PD1',
            'teacher':self.sample_teacher,
            'class_code': 'ABCDEFGH'
        })

        self.assertEqual(response_student.status_code, 403) 
        self.assertEqual(response_teacher.status_code, 201) 
        self.assertEqual(response_admin.status_code, 201) 
