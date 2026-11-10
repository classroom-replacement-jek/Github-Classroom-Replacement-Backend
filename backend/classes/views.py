from rest_framework import viewsets
from .permissions import TeacherAllowed, AdminAllowed, OwnsClass, InClass
from .models import ModelClass
from .serializers import ClassSerializer

class ClassViewSet(viewsets.ModelViewSet):
    queryset = ModelClass.objects.all()
    serializer_class = ClassSerializer

    def get_permissions(self):
        if self.action == 'create':
            permission_classes = [TeacherAllowed | AdminAllowed]
        if self.action == 'retrieve':
            permission_classes = [InClass | OwnsClass | AdminAllowed]
        if self.action in ['update', 'partial_update','destroy']:
            permission_classes = [OwnsClass | AdminAllowed]
        else:
            permission_classes = [AdminAllowed]