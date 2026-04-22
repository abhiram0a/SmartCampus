from django.http import HttpResponse
from django.shortcuts import render, redirect

from teachers.forms import TeacherForm
from .forms import LoginForm, UserForm
from students.forms import StudentForm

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
                login(request, user)
                if user.role== "student":
                    return redirect('student_dashboard')
                elif user.role=="teacher":
                    return redirect('teacher_dashboard')
                else:
                    return redirect('admin:index')
            else:
                return  HttpResponse("Invalid Credentials")
    else:
        login_form= LoginForm()
        
    return render(request, 'accounts/login.html', {'login_form': login_form})

def logout_view(request):
    logout(request)
    return redirect('login')
