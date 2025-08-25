from django.urls import path
from . import views

#function based url
"""
urlpatterns = [
    # display all tasks and create new task
    path('task/', views.tasks, name='tasks'),

    # completed tasks
    path('task/completed', views.Completed_Tasks, name='Completed_Tasks'),

    # uncompleted tasks
    path('task/uncompleted', views.Uncompleted_Tasks, name='Uncompleted_Tasks'),

    # single task(view,update,delete)
    path('task/<int:pk>/', views.task_detail, name='task_detail'),
]
"""

#class based url
urlpatterns = [
    # display all tasks and create new task
    path('task/', views.tasks.as_view(), name='tasks'),

    # completed tasks
    path('task/completed', views.Completed_Tasks.as_view(), name='Completed_Tasks'),

    # uncompleted tasks
    path('task/uncompleted', views.Uncompleted_Tasks.as_view(), name='Uncompleted_Tasks'),

    # single task(view,update,delete)
    path('task/<int:pk>/', views.task_detail.as_view(), name='task_detail'),
]
