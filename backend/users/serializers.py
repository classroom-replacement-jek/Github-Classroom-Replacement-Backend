from rest_framework import serializers
from .models import User, UserManager
from classes.models import ModelClass

class UserSerializer(serializers.ModelSerializer):
    classes_in = serializers.HyperlinkedRelatedField(
        many=True,
        queryset=ModelClass.objects.all(),
        view_name='classes-detail'
    )
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'password', 'user_type', 'classes_in', 'grad_year']