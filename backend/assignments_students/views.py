from django.shortcuts import render
from .models import AssignmentsStudents
from .serializers import AssignmentsStudentsSerializer
from rest_framework import permissions, viewsets
from .permissions import CanAccessAssignmentsStudents

# Create your views here.

class AssignmentsStudentsView(viewsets.ModelViewSet):
    queryset = AssignmentsStudents.objects.all().order_by('id')
    serializer_class = AssignmentsStudentsSerializer
    permission_classes = [CanAccessAssignmentsStudents]
    
    def perform_create(self, serializer):
        serializer.save()