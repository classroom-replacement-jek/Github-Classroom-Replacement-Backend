from rest_framework import viewsets
from .permissions import OwnsClass, InClass
from users.permissions import TeacherAllowed, AdminAllowed
from .models import ModelClass
from .serializers import ClassSerializer

class ClassViewSet(viewsets.ModelViewSet):
    queryset = ModelClass.objects.all()
    serializer_class = ClassSerializer

    def get_permissions(self):
        permission_bindings = {
            'create': [TeacherAllowed],
            'retrieve': [InClass | OwnsClass | AdminAllowed],
            'list': [AdminAllowed],
            'update': [OwnsClass | AdminAllowed],
            'partial_update': [OwnsClass | AdminAllowed],
            'destroy': [OwnsClass | AdminAllowed],
        }
        permissions = permission_bindings.get(self.action, [AdminAllowed])
        return [permission() for permission in permissions]