from . import views
from django.urls import path

urlpatterns = [
    path('', views.login_view, name="login"),
    path('student_register/', views.student_register, name="student_register"),
    path('teacher_register/', views.teacher_register, name="teacher_register"),
    path('logout/', views.logout_view, name="logout"),
    path('admin_dashboard', views.admin_dashboard, name="admin_dashboard"),
    path('delete_student/<int:id>', views.delete_student, name='delete_student'),
    path('teacher_detail/<int:id>', views.teacher_detail, name='teacher_detail'),
    path('delete_teacher/<int:id>', views.delete_teacher, name='delete_teacher'),
    path('delete_department/<int:id>', views.delete_department, name='delete_department'),
    path('edit_department/<int:id>', views.edit_department, name='edit_department'),   
]