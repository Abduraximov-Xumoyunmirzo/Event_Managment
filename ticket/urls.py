from django.urls import path
from .views import TicketViewSet


urlpatterns = [
    path('tickets/', TicketViewSet.as_view({'get': 'list'}) ),
]