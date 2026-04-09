from django.urls import path
from . import views

urlpatterns = [
    path('', views.track_reports, name='track_reports'),
]