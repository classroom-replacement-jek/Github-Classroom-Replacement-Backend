from django.urls import path
from .views import ClassViewSet

urlpatterns = [
    path('classes/', ClassViewSet.as_view({'get': 'list', 'post': 'create'}), name='class-list'),
    path('classes/<int:pk>/', ClassViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}), name='class-detail'),
]