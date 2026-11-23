from django.urls import include, path
from rest_framework import routers

from .views import AssignmentsStudentsView

router = routers.DefaultRouter()
router.register(r"assignments_students", AssignmentsStudentsView, basename='assignments_students')

urlpatterns = [
    path("", include(router.urls)),
]