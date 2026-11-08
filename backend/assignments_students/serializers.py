from .models import AssignmentsStudents
from rest_framework import serializers

class AssignmentsStudentsSerializer(serializers.HyperLinkedModelSerializer):
    student = serializers.HyperlinkedRelatedField(
        many=False,
        read_only=True,
        view_name='users-detail'
    )
    
    assignment = serializers.HyperlinkedRelatedField(
        many=False,
        read_only=True,
        view_name='assignments-detail'
    )
    
    class Meta:
        fields = ['assignment', 'student']