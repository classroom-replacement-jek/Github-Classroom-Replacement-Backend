from rest_framework import permissions, viewsets
from .models import Assignment
from .serializers import AssignmentSerializer

# Create your views here.

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all().order_by('id')
    serializer_class = AssignmentSerializer
    
    def get_permissions(self):
        if self.action in ['get']:
            permission_classes = [permissions.IsAuthenticated]
        else:
            permission_classes = []