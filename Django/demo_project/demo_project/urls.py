"""
URL configuration for demo_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Built-in django admin url
    path('admin/', admin.site.urls),
    
    # We include our custom blog app's urls here.
    # Any request starting with /blog/ will be forwarded to the blog folder.
    path('blog/', include('blog.urls')),
]
