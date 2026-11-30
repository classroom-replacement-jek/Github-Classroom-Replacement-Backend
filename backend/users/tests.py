from django.test import TestCase
from .models import User
from classes.models import ModelClass

class TestUserModel(TestCase):
    def setUp(self):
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
        self.sample_class = ModelClass.objects.create(
            name='ACA PD4',
            teacher = self.teacher,
            class_code = 'qwertyui'
        )

    def test_adding_class(self):
        self.test_student.classes_in.add(self.test_class)
        self.assertEqual(self.test_student.classes_in.count(), 1)

    