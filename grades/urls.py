from django.urls import path
from . import views

urlpatterns = [
    path('', views.grade_list, name='grade_list'),
    path('<int:subject_pk>/students/', views.subject_students, name='subject_students'),
    path('<int:pk>/detail/', views.grade_detail, name='grade_detail'),
    path('create/', views.grade_create, name='grade_create'),
    path('<int:pk>/update/', views.grade_update, name='grade_update'),
    path('<int:pk>/delete/', views.grade_delete, name='grade_delete'),
]