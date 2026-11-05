from .models import Assignment
from rest_framework import serializers

class AssignmentSerializer(serializers.HyperlinkedModelSerializer):
    student = serializers.HyperlinkedRelatedField(
        many=False,
        read_only=True,
        view_name='users-detail'
    )
    
    class Meta:
        model = Assignment
        fields = ['name', 'description', 'student', 'status', 'due_date', 'repository_link']