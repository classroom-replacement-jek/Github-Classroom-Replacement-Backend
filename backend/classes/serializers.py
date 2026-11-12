from rest_framework import serializers
from .models import Class

class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = Class
        fields = ['name', 'class_code', 'teacher']
        read_only_fields = ['teacher']

    def create(self, validated_data):
        teacher = self.context['request'].user
        return Class.objects.create(teacher=teacher, **validated_data)