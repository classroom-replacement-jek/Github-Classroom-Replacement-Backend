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
        return True
        
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        
        if request.user.id == obj.creator.id:
            return True
    
        if self.class_id != None:
            class_id = obj.class_id
            return (request.user.classes_in.filter(id=class_id).exists() 
                    or self.class_id.teacher.id == request.user.id)
        
        return False