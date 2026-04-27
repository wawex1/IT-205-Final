from django.urls import path
from . import views

urlpatterns = [
    path('', views.subject_list, name='subject_list'),
    path('<int:pk>/', views.subject_detail, name='subject_detail'),
    path('create/', views.subject_create, name='subject_create'),
    path('<int:pk>/update/', views.subject_update, name='subject_update'),
    path('<int:pk>/delete/', views.subject_delete, name='subject_delete'),
    path('<int:subject_pk>/unenroll/<int:student_pk>/', views.unenroll_student, name='unenroll_student'),
]