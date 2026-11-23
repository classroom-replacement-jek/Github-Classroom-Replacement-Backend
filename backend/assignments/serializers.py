from .models import Assignment
from rest_framework import serializers
from classes.models import ModelClass

class AssignmentSerializer(serializers.HyperlinkedModelSerializer):
    class_id = serializers.PrimaryKeyRelatedField(
        queryset=ModelClass.objects.all()
    )
    
    class Meta:
        model = Assignment
        fields = ['id','name', 'description', 'class_id', 'due_date', 'repository_link']