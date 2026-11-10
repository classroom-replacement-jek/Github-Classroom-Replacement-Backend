from rest_framework import viewsets

from .models import ModelClass
from .serializers import ClassSerializer

class ClassViewSet(viewsets.ModelViewSet):
    queryset = ModelClass.objects.all()
    serializer_class = ClassSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'destroy']:
            permission_classes = []
        else:
            permission_classes = []