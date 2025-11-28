from django.urls import path
from .views import EventViewSet, CategoryViewSet

urlpatterns = [
    path('event-view/', EventViewSet.as_view({'get': 'list', 'post': 'create'}), name='event-list'),
    path('category-view/', CategoryViewSet.as_view({'get': 'list', 'post': 'create'}), name='category-list'),
]