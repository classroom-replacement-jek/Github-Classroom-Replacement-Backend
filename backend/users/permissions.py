from rest_framework.permissions import BasePermission

def user_type(user, type):
    return user.user_type >= type

class TeacherAllowed(BasePermission):
    def has_permission(self, request, view):
        return user_type(request.user, 1)

class AdminAllowed(BasePermission):
    def has_permission(self, request, view):
        return user_type(request.user, 2)

class IsRequestedUser(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user)
    def has_object_permission(self, request, view, obj):
        return obj == request.user