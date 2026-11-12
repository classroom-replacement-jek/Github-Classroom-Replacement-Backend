from rest_framework import serializers
from .models import User, UserManager

class UserSerializer(serializers.ModelSerializer):
    classes_in = serializers.HyperlinkedRelatedField(
        many=True,
        read_only=False,
        view_name='classes-detail'
    )
    class Meta:
        model = User
        fields = ['id', 'email', 'username', 'password', 'user_type', 'classes_in', 'grad_year']