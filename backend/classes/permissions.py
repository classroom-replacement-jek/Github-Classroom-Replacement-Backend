from rest_framework.permissions import BasePermission

def user_type(user, type):
    return user.user_type >= type

class TeacherAllowed(BasePermission):
    def has_permission(self, request, view):
        return user_type(request.user, 1)
    def has_object_permission(self, request, view, obj):
        return user_type(request.user, 1)

class AdminAllowed(BasePermission):
    def has_permission(self, request, view):
        return user_type(request.user, 2)
    def has_object_permission(self, request, view, obj):
        return user_type(request.user, 2)

class InClass(BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user in obj.students.all()
    
class OwnsClass(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.teacher == request.user and user_type(request.user, 1)