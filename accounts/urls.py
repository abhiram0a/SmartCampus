from . import views
from django.urls import path

urlpatterns = [
    path('', views.login_view, name="login"),
    path('student_register/', views.student_register, name="student_register"),
    path('teacher_register/', views.teacher_register, name="teacher_register"),
    path('logout/', views.logout_view, name="logout")
]