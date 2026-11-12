from django.db import models
from django.utils import timezone
from users.models import CustomUser
from classes.models import ModelClass


# Create your models here.
class Assignment(models.Model):
    name = models.CharField(max_length=20)
    description = models.TextField()
    due_date = models.DateField(default=timezone.now())
    repository_link = models.URLField(max_length=200)
    creator = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    class_id = models.ForeignKey(ModelClass, on_delete=models.CASCADE)