from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('event/<int:event_id>/delete/', views.delete_event, name='delete_event'),
]