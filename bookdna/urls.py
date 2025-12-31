"""
URL configuration for bookdna project.
"""
from django.urls import path, include

urlpatterns = [
    path('', include('waitlist.urls')),
]

