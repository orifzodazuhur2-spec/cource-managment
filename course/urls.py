from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('create-course', views.course_create, name='course_create'),
    path('update-course/<int:pk>', views.course_update, name='course_update'),
    path('delete-course/<int:pk>', views.course_delete, name='course_delete'),
    path('statistics/', views.statistics, name='statistics'),
]
