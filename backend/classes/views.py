from rest_framework import viewsets
from .permissions import TeacherAllowed, AdminAllowed, OwnsClass, InClass
from .models import Class
from .serializers import ClassSerializer

class ClassViewSet(viewsets.ModelViewSet):
    queryset = Class.objects.all()
    serializer_class = ClassSerializer

    def get_permissions(self):
        permission_bindings = {
            'create': [TeacherAllowed | AdminAllowed],
            'retrieve': [InClass | OwnsClass | AdminAllowed],
            'list': [AdminAllowed],
            'update': [OwnsClass | AdminAllowed],
            'partial_update': [OwnsClass | AdminAllowed],
            'destroy': [OwnsClass | AdminAllowed],
        }
        return permission_bindings[self.action]
