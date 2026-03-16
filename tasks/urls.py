from django.urls import path 
from . import views

urlpatterns = [
    # Define your URL patterns here
    path('', views.task_list, name='task_list'),
    path('test/', views.test, name='test'),
]