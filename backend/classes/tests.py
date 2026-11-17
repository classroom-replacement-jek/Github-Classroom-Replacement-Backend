from django.test import TestCase
from .models import Class

class TestClassModel(TestCase):
    def setUp(self):
        self.Class = self.Class