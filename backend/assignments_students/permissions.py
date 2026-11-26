from rest_framework.permissions import AllowAny, BasePermission
from rest_framework.permissions import SAFE_METHODS
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from django.contrib.auth import authenticate
from .models import AssignmentsStudents

class CanAccessAssignmentsStudents(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        elif request.method in ["POST"] or (request.method == "GET" and view.action == 'list'):
            return request.user.user_type > 0
        return True
    
    def has_object_permission(self, request, view, obj):
        if request.method in ["GET", "QUERY", "HEAD", "PATCH"]:
            return (request.user.id == obj.student.id) or (request.user.user_type > 0)
            # for get it should be fine if have students and all teachers access
        elif request.method in ["DELETE"]:
            return request.user.user_type > 0
        
        return False
        # else we should probably make it just admins/superusers