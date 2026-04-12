from django.urls import path
from . import views

# This file maps the URL paths to the View functions we defined in views.py

urlpatterns = [
    # Route: /blog/
    # This calls the 'welcome_view' function.
    path('', views.welcome_view, name='home'),
    
    # Route: /blog/api/articles/
    # This calls the 'article_list_api' function.
    path('api/articles/', views.article_list_api, name='article_api'),
]
