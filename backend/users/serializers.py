from rest_framework import serializers
from .models import User
from classes.models import ModelClass

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    classes_in = serializers.HyperlinkedRelatedField(
        many=True,
        view_name='classes-detail',
        queryset=ModelClass.objects.all(),
        required=False
    )

    class Meta:
        model = User
        fields = [
            'id', 'email', 'username', 'password',
            'user_type', 'classes_in', 'grad_year'
        ]

    def create(self, validated_data):
        password = validated_data.pop('password')

        return User.objects.create_user(
            password=password,
            **validated_data
        )