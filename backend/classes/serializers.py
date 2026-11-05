from rest_framework import serializers
from .models import ModelClass

class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModelClass
        fields = ['name', 'class_code', 'teacher', 'assignments']
        read_only_fields = ['teacher']

    def create(self, validated_data):
        teacher = self.context['request'].user
        return ModelClass.objects.create(teacher=teacher, **validated_data)