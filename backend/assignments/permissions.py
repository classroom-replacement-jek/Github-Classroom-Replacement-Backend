from rest_framework.permissions import AllowAny, BasePermission
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from django.contrib.auth import authenticate

from rest_framework.permissions import BasePermission, SAFE_METHODS

"""
PERMISSIONS WE NEED
can edit assignment (must edit all instances of this assignment)
can change assignment status
split this into seperate assignment_students app
"""

class CanAccessAssignment(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if request.method == "POST":
            return request.user.user_type > 0

        return True
        
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS or request.user.id == obj.creator.id:
            return True
        
        if request.user.user_type < 1:
            return False
    
        if obj.class_id != None:            
            isTeacherAllowed = (request.user.user_type == 1 and obj.class_id.teacher.id == request.user.id)
            isAdminAllowed = request.user.user_type > 1
            
            return isTeacherAllowed or isAdminAllowed
        
        return False