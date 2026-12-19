from rest_framework.permissions import BasePermission

def user_type(user, type):
    return user.user_type >= type

class InClass(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user)
    def has_object_permission(self, request, view, obj):
        return obj.students.filter(id=request.user.id).exists()
    
class OwnsClass(BasePermission):
    def has_permission(self, request, view):
        return user_type(request.user, 1)
    def has_object_permission(self, request, view, obj):
        return obj.teacher == request.user