from django.test import TestCase
from .models import User
from classes.models import ModelClass

class TestUserModel(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = User.objects.create_user(
            username='testAdmin',
            password='yea',
            email='testadmin@gmail.com',
            user_type=2,
            grad_year=2028,
        )
        cls.teacher = User.objects.create_user(
            username='testTeacher',
            password='123456',
            email='teacher@gmail.com',
            user_type=1,
            grad_year=1999,
        )
        cls.test_class = ModelClass.objects.create(
            name='ACA PD4',
            teacher = cls.teacher,
            class_code = 'qwertyui'
        )
        cls.test_student = User.objects.create_user(
            username='testStudent',
            password='qwerty',
            email='student@gmail.com',
            user_type=0,
            grad_year=2029,
        )
    
    def test_user_creation(self):
        user = User.objects.create_user(
            username='testStudent',
            password='qwerty',
            email='student@gmail.com',
            user_type=0,
            grad_year=2029,
        )
        self.assertEqual(user.username, 'testStudent')
        self.assertTrue(user.check_password('qwerty'))
        self.assertEqual(user.email, 'student@gmail.com')
        self.assertEqual(user.user_type, 0)
        self.assertEqual(user.grad_year, 2029)

    def test_admin_creation(self):
        admin_user = User.objects.create_user(
            username='testAdmin',
            password='yea',
            email='testadmin@gmail.com',
            user_type=2,
            grad_year=2028,
        )
        self.assertEqual(admin_user.username, 'testAdmin')
        self.assertEqual(admin_user.email, 'testadmin@gmail.com')
        self.assertEqual(admin_user.user_type, 2)
        self.assertEqual(admin_user.grad_year, 2028)

    def test_adding_class(self):
        self.test_student.classes_in.add(self.test_class)
        self.assertEqual(self.test_student.classes_in.count(), 1)