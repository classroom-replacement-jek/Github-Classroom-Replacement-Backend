from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework.reverse import reverse
from .models import ModelClass
from users.models import User
from .views import ClassViewSet

class TestClassModel(TestCase):
    def setUp(self):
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
        self.sample_teacher2 = User.objects.create_user(
            username='testTeacher2',
            password='123456',
            email='teacher2@gmail.com',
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
        self.sample_class2 = ModelClass.objects.create(
            name='APCSP PD7',
            teacher = self.sample_teacher,
            class_code = 'BBBBFFFF'
        )
        self.sample_class3 = ModelClass.objects.create(
            name='APCSP PD7',
            teacher = self.sample_teacher2,
            class_code = 'CCCCGGGG'
        )
        self.sample_student.classes_in.set([self.sample_class])


    def test_gets(self):
        self.client.force_authenticate(user=self.sample_student)
        response_student_detail = self.client.get(reverse('classes-detail', args=[self.sample_class.id]))
        response_student_detail2 = self.client.get(reverse('classes-detail', args=[self.sample_class2.id]))
        response_student_list = self.client.get(reverse('classes-list'))

        self.client.force_authenticate(user=self.sample_teacher)
        response_teacher_detail = self.client.get(reverse('classes-detail', args=[self.sample_class.id]))
        response_teacher_detail2 = self.client.get(reverse('classes-detail', args=[self.sample_class2.id]))
        response_teacher_list = self.client.get(reverse('classes-list'))

        self.client.force_authenticate(user=self.sample_admin)
        response_admin_detail = self.client.get(reverse('classes-detail', args=[self.sample_class.id]))
        response_admin_detail2 = self.client.get(reverse('classes-detail', args=[self.sample_class2.id]))
        response_admin_detail3 = self.client.get(reverse('classes-detail', args=[self.sample_class3.id]))
        response_admin_list = self.client.get(reverse('classes-list'))

        self.assertEqual(response_student_detail.status_code, 200)
        self.assertEqual(response_student_detail2.status_code, 403)
        self.assertEqual(response_student_list.status_code, 403)

        self.assertEqual(response_teacher_detail.status_code, 200)
        self.assertEqual(response_teacher_detail2.status_code, 200)
        self.assertEqual(response_teacher_list.status_code, 403)
        self.assertEqual(response_teacher_list.status_code, 403)

        self.assertEqual(response_admin_detail.status_code, 200)
        self.assertEqual(response_admin_detail2.status_code, 200)
        self.assertEqual(response_admin_list.status_code, 200)

    def test_posts(self):
        self.client.force_authenticate(user=self.sample_student)
        response_student = self.client.post(reverse('classes-list'),{
            'name': 'ABC PD1',
            'class_code': 'ABCDEFGH'
        })

        
        self.client.force_authenticate(user=self.sample_teacher)
        response_teacher = self.client.post(reverse('classes-list'),{
            'name': 'ABC PD1',
            'class_code': 'BCDEFGHI'
        })

        self.client.force_authenticate(user=self.sample_admin)
        response_admin = self.client.post(reverse('classes-list'),{
            'name': 'ABC PD1',
            'class_code': 'CDEFGHIJ'
        })

        self.assertEqual(response_student.status_code, 403) 
        self.assertEqual(response_teacher.status_code, 201) 
        self.assertEqual(response_admin.status_code, 201) 

    def test_puts(self):
        self.client.force_authenticate(user=self.sample_student)
        response_student = self.client.put(reverse('classes-detail', args=[self.sample_class.id]),{
            'name': 'ABC PD1',
            'teacher':self.sample_teacher,
            'class_code': 'AAAAEEEE'
        })
        self.client.force_authenticate(user=self.sample_teacher)
        response_teacher = self.client.put(reverse('classes-detail', args=[self.sample_class.id]),{ 
            'name': 'ABC PD2',
            'teacher':self.sample_teacher,
            'class_code': 'AAAAEEEE'
        })
        self.client.force_authenticate(user=self.sample_admin)
        response_admin = self.client.put(reverse('classes-detail', args=[self.sample_class.id]),{ 
            'name': 'ABC PD3',
            'teacher':self.sample_teacher,
            'class_code': 'AAAAEEEE'
        })

        self.assertEqual(response_student.status_code, 403)  
        self.assertEqual(response_teacher.status_code, 200)
        self.assertEqual(response_admin.status_code, 200)

    def test_patches(self):
        self.client.force_authenticate(user=self.sample_student)
        response_student = self.client.patch(reverse('classes-detail', args=[self.sample_class.id]),{
            'name': 'ABC PD1',
        })
        self.client.force_authenticate(user=self.sample_teacher)
        response_teacher = self.client.patch(reverse('classes-detail', args=[self.sample_class.id]),{ 
            'name': 'ABC PD2',
        })
        self.client.force_authenticate(user=self.sample_admin)
        response_admin = self.client.patch(reverse('classes-detail', args=[self.sample_class.id]),{ 
            'name': 'ABC PD3',
        })

        self.assertEqual(response_student.status_code, 403)  
        self.assertEqual(response_teacher.status_code, 200)
        self.assertEqual(response_admin.status_code, 200)

    def test_deletes(self):
        self.client.force_authenticate(user=self.sample_student)
        response_student = self.client.delete(reverse('classes-detail', args=[self.sample_class.id]))
        self.client.force_authenticate(user=self.sample_teacher)
        response_teacher = self.client.delete(reverse('classes-detail', args=[self.sample_class.id]))
        self.client.force_authenticate(user=self.sample_admin)
        response_admin = self.client.delete(reverse('classes-detail', args=[self.sample_class2.id]))

        self.assertEqual(response_student.status_code, 403)  
        self.assertEqual(response_teacher.status_code, 204)
        self.assertEqual(response_admin.status_code, 204)