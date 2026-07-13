from django.urls import path 
from . import views 

urlpatterns = [
    path('', views.home, name='home'),
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/<int:task_id>/', views.task_detail, name='task_detail'),
    path('tasks/search/', views.task_search, name='task_search'),
    #path('api/example/', views.api_example, name='api_example'),
]
