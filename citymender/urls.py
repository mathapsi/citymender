from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('report/', include('reports.urls')),
    path('track/', include('tracking.urls')),
]