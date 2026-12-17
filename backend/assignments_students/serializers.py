from .models import AssignmentsStudents
from rest_framework import serializers
from users.models import User
from assignments.models import Assignment

class AssignmentsStudentsSerializer(serializers.HyperlinkedModelSerializer):
    student = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all()
    )

    assignment = serializers.PrimaryKeyRelatedField(
        queryset=Assignment.objects.all()
    )
    
    class Meta:
        model = AssignmentsStudents
        fields = ['id', 'assignment', 'student', 'status']