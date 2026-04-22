from django.shortcuts import render, redirect
from django.http import HttpResponse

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
    student= request.user.student_profile
    if request.method=="POST":
        form= StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_dashboard')
    else:
        form= StudentForm(instance= student)
    return render(request, 'students/edit_student_profile.html', {'form': form})