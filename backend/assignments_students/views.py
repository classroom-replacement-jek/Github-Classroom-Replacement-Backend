from django.shortcuts import render
from .models import AssignmentsStudents
from .serializers import AssignmentsStudentsSerializer
from rest_framework import permissions, viewsets

# Create your views here.

class AssignmentsStudentsView(viewsets.ModelViewSet):
    queryset = AssignmentsStudents.objects.all().order_by('id')
    serializer_class = AssignmentsStudentsSerializer
    permission_classes = [permissions.IsAuthenticated]