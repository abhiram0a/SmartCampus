from django.http import HttpResponse
from django.shortcuts import render, redirect

from teachers.forms import TeacherForm
from .forms import LoginForm, UserForm
from students.forms import StudentForm
from core.forms import DepartmentForm
from django.contrib.auth.decorators import login_required
from core.models import *
from students.models import *
from teachers.models import *


from django.contrib.auth import login, logout, authenticate


def student_register(request):
    if request.method=="POST":
        user_form= UserForm(request.POST)
        student_form= StudentForm(request.POST)
        
        if user_form.is_valid() and student_form.is_valid():
            
            user= user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.role= 'student'
            user.save()
            
            student= student_form.save(commit=False)
            student.user= user
            student.save()
            return redirect('login')
    else:
        user_form= UserForm()
        student_form= StudentForm()
            
    return render(request, 'accounts/student_register.html', {'user_form': user_form, 'student_form': student_form})


def teacher_register(request):
    if request.method=="POST":
        user_form= UserForm(request.POST)
        teacher_form= TeacherForm(request.POST)
        
        if user_form.is_valid() and teacher_form.is_valid():
            
            user= user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.role= 'teacher'
            user.save()
            
            teacher= teacher_form.save(commit=False)
            teacher.user= user
            teacher.save()
            return redirect('login')
    else:
        user_form= UserForm()
        teacher_form= TeacherForm()
            
    return render(request, 'accounts/teacher_register.html', {'user_form':user_form, 'teacher_form':teacher_form})


def login_view(request):
    if request.method=="POST":
        login_form= LoginForm(request.POST)
        
        if login_form.is_valid():
            username= login_form.cleaned_data['username']
            password= login_form.cleaned_data['password']
            user= authenticate(request, username=username, password=password)
            
            if user is not None:
                
                if user.is_superuser:
                    login(request, user)
                    return redirect('admin_dashboard')
                
                if user.role== "student" and not user.student_profile.is_approved:
                        return HttpResponse("""<h1 style="font-size:50px; color:red;">Your account is not approved yet</h1><h2 style="font-size:30px;">Please wait for teacher approval.</h2>""")
                login(request, user)
                
                
                if user.role=="student":
                    return redirect('student_dashboard')
                elif user.role=="teacher":
                    return redirect('teacher_dashboard')
            else:
                return  HttpResponse("Invalid Credentials")
    else:
        login_form= LoginForm()
        
    return render(request, 'accounts/login.html', {'login_form': login_form})

def logout_view(request):
    logout(request)
    return redirect('login')



@login_required
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('login')
    
    students= Student.objects.all()
    teachers= Teacher.objects.all()
    departments= Department.objects.all()
    
    return render(request, 'accounts/admin/admin_dashboard.html', {'students':students, 'teachers':teachers, 'departments':departments})

@login_required
def delete_student(request, id):
    student= Student.objects.get(id=id)
    student.user.delete()
    return redirect('admin_dashboard')

@login_required
def teacher_detail(request, id):
    teacher= Teacher.objects.get(id=id)
    return render (request, 'accounts/admin/teacher_detail.html', {'teacher':teacher})

@login_required
def delete_teacher(request, id):
    teacher= Teacher.objects.get(id=id)
    teacher.user.delete()
    return redirect('admin_dashboard')

@login_required
def delete_department(request, id):
    department= Department.objects.get(id=id)
    department.delete()
    return redirect('admin_dashboard')

@login_required
def edit_department(request, id):
    department= Department.objects.get(id=id)
    
    if request.method=="POST":
        department_form= DepartmentForm(request.POST, instance= department)
        if department_form.is_valid():
            department_form.save()
            return redirect('admin_dashboard')    
    else:
        department_form= DepartmentForm(instance= department)
        return render(request, 'accounts/admin/edit_department.html', {'department_form':department_form})
    
# @login_required
# def add_department(request):
#     if request.method=="POST":
#         department_form= DepartmentForm(request.POST)
#         if department_form.is_valid():
#             department= department_form
#             department.save()
#             return redirect('admin_dashboard')
#     else