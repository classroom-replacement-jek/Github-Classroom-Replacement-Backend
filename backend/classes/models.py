from django.db import models
from django.utils.crypto import get_random_string
import string

def generate_class_code():
    return get_random_string(length=8, allowed_chars=string.ascii_letters)

class ModelClass(models.Model):
    name = models.CharField(max_length=20)
    class_code = models.CharField(max_length=8, default=generate_class_code, unique=True)
    teacher = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='classes_owned')

    # how to make this randomly generate?