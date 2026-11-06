from django.db import models
from assignments.models import Assignment
from users.models import CustomUser

# Create your models here.

class AssignmentsStudents(models.Model):
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)