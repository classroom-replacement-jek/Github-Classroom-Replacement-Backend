from django.test import TestCase
from .models import ModelClass
from django.contrib.auth import get_user_model

User = get_user_model()

class TestClassModel(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.teacher = User.objects.create_user(
            username='testTeacher',
            password='123456',
            email='teacher@gmail.com',
            user_type=1,
            grad_year=1999,
        )

    def test_class_creation(self):
        testClass = ModelClass.objects.create(
            name='ACA PD4',
            teacher = self.teacher
        )
        self.assertEqual(testClass.name, 'ACA PD4')
        self.assertEqual(testClass.teacher.email, 'teacher@gmail.com')
        self.assertIsNotNone(testClass.class_code)
        self.assertEqual(len(testClass.class_code), 8)

    