from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import User

class TestUserModel(TestCase):
    def setUp(self):
        self.user = get_user_model()

    def test_student_creation(self):
        user = User.objects.create_user(
            username='testStudent',
            password='qwerty',
            email='student@gmail.com',
            user_type=0,
            grad_year=2029,
        )
        self.assertEqual(user.username, 'testStudent')
        self.assertEqual(user.password, 'qwerty')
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

    def test_missing_user_type_creation(self):
        with self.assertRaises(TypeError):
            self.User.objects.create_user(
                username='eee',
                password='beep',
                email='eee@gmail.com',
                grad_year=2028,
            )
