from django.db import models
from django.utils import timezone


# Create your models here.
class Assignment(models.Model):
    STATUS_CHOICES = [
        (0, "Not Started"),
        (1, "In Progress"),
        (2, "Completed")
    ]
    
    name = models.CharField(max_length=20)
    description = models.TextField()
    student = models.ForeignKey("STUDENT MODEL", on_delete=models.CASCADE)
    # fix this foreign key when apps are merged
    status = models.SmallIntegerField(choices=STATUS_CHOICES)
    due_date = models.DateField(default=timezone.now())
    repository_link = models.URLField(max_length=200)