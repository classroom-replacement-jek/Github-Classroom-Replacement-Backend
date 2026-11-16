from django.db import models
from assignments.models import Assignment
from users.models import CustomUser

# Create your models here.

class AssignmentsStudents(models.Model):
    STATUS_CHOICES = [
        (0, "Not Started"), 
        (1, "In Progress"), 
        (2, "Submitted")
    ]
    
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    status = models.SmallIntegerField(choices=STATUS_CHOICES)