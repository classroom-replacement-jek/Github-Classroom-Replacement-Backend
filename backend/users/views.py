from rest_framework import viewsets

from .models import User
from .serializers import UserSerializer
from .permissions import TeacherAllowed, IsRequestedUser
from rest_framework.permissions import AllowAny

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        permission_bindings = {
            'create': [AllowAny],
            'retrieve': [IsRequestedUser | TeacherAllowed],
            'list': [TeacherAllowed],
            'update': [IsRequestedUser | TeacherAllowed],
            'partial_update': [IsRequestedUser | TeacherAllowed],
            'destroy': [IsRequestedUser | TeacherAllowed],
        }
        permissions = permission_bindings.get(self.action, [TeacherAllowed])
        return [permission() for permission in permissions]
