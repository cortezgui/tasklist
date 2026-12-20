from django.urls import path

from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('adicionar/', views.add_task, name='add_task'),
    path('remover/', views.remove_task, name='remove_task'),
    path('limpar/', views.clear_tasks, name='clear_tasks'),
]
