from django.shortcuts import render, redirect
from django.http import HttpResponse

from accounts.forms import UserForm, UserUpdateForm
from students.forms import StudentForm
from .models import *
from django.contrib.auth.decorators import login_required

@login_required
def student_dashboard(request):
    if request.user.role != 'student':
        return redirect('login')
    
    student = request.user.student_profile
    return render (request, 'students/student_dashboard.html', {'student':student})

@login_required
def edit_student_profile(request):
    user= request.user
    student= request.user.student_profile
    
    if request.method=="POST":
        user_form= UserUpdateForm(request.POST, instance=user)
        student_form= StudentForm(request.POST, instance=student)
        if user_form.is_valid() and student_form.is_valid():
            user_form.save()
            student_form.save()
            return redirect('student_dashboard')
    else:
        user_form= UserUpdateForm(instance=user)
        student_form= StudentForm(instance= student)
    return render(request, 'students/edit_student_profile.html', {'user_form':user_form, 'student_form': student_form})