from django.contrib import admin
from django.urls import path, include
from myapp import views
from . import api_views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('', views.LoginView, name='home'),
    path('login/', views.LoginView, name='login'),
    path('base/', views.Basepage, name='base'),
    path('logout/', views.LogoutView, name='logout'),
    path('register/', views.RegisterView, name='register'),
    path('taskdetail/', views.TaskDetails, name='taskdetail'),
    path('taskinfo/<int:pk>/', views.TaskInfo, name='TaskInfo'),
    path('taskupdate/<int:pk>/', views.UpdateTask, name='UpdateTask'),
    path('taskdelete/<int:pk>/', views.DeleteTask, name='DeleteTask'),
    path('api/tasks/', api_views.TaskListCreateAPIView.as_view(), name='api_tasks'),
    path('api/tasks/<int:pk>/', api_views.TaskDetailAPIView.as_view(), name='api_task_detail'),
    path('api/token/', obtain_auth_token, name='api_token'),
]
