from rest_framework.permissions import BasePermission

def user_type(user, minimum_type):
    return (
        user.is_authenticated
        and user.user_type >= minimum_type
    )

class TeacherAllowed(BasePermission):
    def has_permission(self, request, view):
        return user_type(request.user, 1)

class AdminAllowed(BasePermission):
    def has_permission(self, request, view):
        return user_type(request.user, 2)

class IsRequestedUser(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated
    def has_object_permission(self, request, view, obj):
        return obj == request.user