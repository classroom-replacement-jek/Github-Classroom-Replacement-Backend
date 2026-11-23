from rest_framework import permissions, viewsets
from .models import Assignment
from .serializers import AssignmentSerializer
from .permissions import CanAccessAssignment

# Create your views here.

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all().order_by('id')
    serializer_class = AssignmentSerializer
    permission_classes = [CanAccessAssignment]
    
    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)