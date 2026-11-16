from django.test import TestCase
from .models import User

class TestAdminModel(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(
            username='testadmin',
            email='testadmin@gmail.com',
            password='1234',
            user_type=2,
            grad_year=2028
        )
    