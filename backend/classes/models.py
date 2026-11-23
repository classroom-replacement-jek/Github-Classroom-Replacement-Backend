from django.db import models

class ModelClass(models.Model):
    name = models.CharField(max_length=20)
    class_code = models.CharField(max_length=8)
    teacher = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='classes_owned')

    # how to make this randomly generate?