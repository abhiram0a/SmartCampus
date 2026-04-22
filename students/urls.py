from . import views
from django.urls import path

urlpatterns = [
    path('student_dashboard/', views.student_dashboard, name='student_dashboard'),
    path('edit_student_profile/', views.edit_student_profile, name= 'edit_student_profile'),
]