from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from .models import User
from .views import UserViewSet

class TestUserModel(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.view = UserViewSet.as_view(actions={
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
            user_type=0,
            grad_year=2029,
        )

    def test_posts(self):
        response = self.client.post(reverse('users-list'), {
            'username': 'testUser',
            'password': 'testpassword',
            'email': 'testuser@gmail.com'
        })

        duplicate_response = self.client.post(reverse('users-list'),{
            'username': 'testUser',
            'password': 'testpassword',
            'email': 'testuser@gmail.com'
        })
        self.assertEqual(response.status_code, 201)
        self.assertEqual(duplicate_response.status_code, 400)

    def test_gets(self):
        self.client.force_authenticate(user=self.sample_student)
        student_response_list = self.client.get(reverse('users-list'))
        student_response_detail_self = self.client.get(reverse('users-detail', args=[self.sample_student.id]))
        student_response_detail_other = self.client.get(reverse('users-detail', args=[self.sample_teacher.id]))

        self.client.force_authenticate(user=self.sample_teacher)
        teacher_response_list = self.client.get(reverse('users-list'))
        teacher_response_detail_self = self.client.get(reverse('users-detail', args=[self.sample_teacher.id]))
        teacher_response_detail_other = self.client.get(reverse('users-detail', args=[self.sample_student.id]))

        self.client.force_authenticate(user=self.sample_admin)
        admin_response_list = self.client.get(reverse('users-list'))
        admin_response_detail_self = self.client.get(reverse('users-detail', args=[self.sample_admin.id]))
        admin_response_detail_other = self.client.get(reverse('users-detail', args=[self.sample_teacher.id]))


        self.assertEqual(student_response_list.status_code, 403)
        self.assertEqual(student_response_detail_self.status_code, 200)
        self.assertEqual(student_response_detail_other.status_code, 403)

        self.assertEqual(teacher_response_list.status_code, 200)
        self.assertEqual(teacher_response_detail_self.status_code, 200)
        self.assertEqual(teacher_response_detail_other.status_code, 200)

        self.assertEqual(admin_response_list.status_code, 200)
        self.assertEqual(admin_response_detail_self.status_code, 200)
        self.assertEqual(admin_response_detail_other.status_code, 200)

    def test_puts(self):
        self.client.force_authenticate(user=self.sample_student)
        student_response_self = self.client.put(reverse('users-detail', args=[self.sample_student.id]), {
            'username': 'updatedStudent',
            'password': 'updatedPassword',
            'email': 'student@gmail.com'
        })
        student_response_other = self.client.put(reverse('users-detail', args=[self.sample_teacher.id]), {
            'username': 'updatedTeacher',
            'password': 'updatedPassword',
            'email': 'teacher@gmail.com',
            'user_type': 1
        })

        self.client.force_authenticate(user=self.sample_teacher)
        teacher_response_self = self.client.put(reverse('users-detail', args=[self.sample_teacher.id]), {
            'username': 'updatedTeacher2',
            'password': 'updatedPassword',
            'email': 'teacher@gmail.com',
            'user_type': 1
        })
        teacher_response_other = self.client.put(reverse('users-detail', args=[self.sample_student.id]), {
            'username': 'updatedStudent2',
            'password': 'updatedPassword',
            'email': 'student@gmail.com'
        })

        
        self.client.force_authenticate(user=self.sample_admin)
        admin_response_self = self.client.put(reverse('users-detail', args=[self.sample_admin.id]), {
            'username': 'updatedAdmin',
            'password': 'updatedPassword',
            'email': 'testAdmin@gmail.com',
            'user_type': 2
        })
        admin_response_other = self.client.put(reverse('users-detail', args=[self.sample_student.id]), {
            'username': 'updatedStudent',
            'password': 'updatedPassword',
            'email': 'student@gmail.com'
        })

        self.assertEqual(student_response_self.status_code, 200)
        self.assertEqual(student_response_other.status_code, 403)
        self.assertEqual(teacher_response_self.status_code, 200)
        self.assertEqual(teacher_response_other.status_code, 200)
        self.assertEqual(admin_response_self.status_code, 200)
        self.assertEqual(admin_response_other.status_code, 200)

    def test_deletes(self):
        self.client.force_authenticate(user=self.sample_student)
        student_response_other = self.client.delete(reverse('users-detail', args=[self.sample_teacher.id]))
        student_response_self = self.client.delete(reverse('users-detail', args=[self.sample_student.id]))



        self.client.force_authenticate(user=self.sample_admin)
        admin_response_other = self.client.delete(reverse('users-detail', args=[self.sample_teacher.id]))
        admin_response_self = self.client.delete(reverse('users-detail', args=[self.sample_admin.id]))
        
        self.assertEqual(student_response_other.status_code, 403)
        self.assertEqual(student_response_self.status_code, 204)
        self.assertEqual(admin_response_other.status_code, 204)
        self.assertEqual(admin_response_self.status_code, 204)