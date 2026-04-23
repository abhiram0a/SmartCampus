from . import views
from django.urls import path

urlpatterns = [
    path('teacher_dashboard/', views.teacher_dashboard, name= 'teacher_dashboard'),
    path('teacher_profile/', views.teacher_profile, name= 'teacher_profile'),
    path('edit_teacher_profile/', views.edit_teacher_profile, name= 'edit_teacher_profile'),
    path('student/<int:id>', views.student_detail, name= 'student_detail'),
    path('approve/<int:id>/', views.approve_student, name= 'approve_student'),
    path('reject/<int:id>/', views.reject_student, name= 'reject_student'),
]