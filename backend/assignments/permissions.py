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

class CanEditAssignment(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        
    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:
            return True
        return request.user.id == obj.creator.id