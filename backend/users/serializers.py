from rest_framework import serializers
from .models import User, UserManager

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'password', 'user_type', 'classes_in', 'grad_year']