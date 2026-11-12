from .models import Assignment
from rest_framework import serializers

class AssignmentSerializer(serializers.HyperlinkedModelSerializer):
    class_id = serializers.HyperlinkedRelatedField(
        many=False,
        read_only=True,
        view_name='classes-detail'
    )
    class Meta:
        model = Assignment
        fields = ['name', 'description', 'class_id', 'due_date', 'repository_link']