from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list_html, name='task_list_html'),
    path('api/tasks', views.api_tasks, name='api_tasks'),
    path('api/tasks/<int:pk>', views.api_task_detail, name='api_task_detail'),
]