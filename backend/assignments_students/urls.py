from django.urls import include, path
from rest_framework import routers

from . import views

router = routers.DefaultRouter()
router.register(r"assignments_students", views.QuestionViewSet, basename='assignments_students')

urlpatterns = [
    path("", include(router.urls)),
]