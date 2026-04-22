from django.shortcuts import render, redirect
from django.http import HttpResponse
from students.models import Student
from django.contrib.auth.decorators import login_required

from teachers.forms import TeacherForm
from students.models import Student


@login_required
def teacher_dashboard(request):
    if request.user.role != 'teacher':
        return redirect('login')
    
    teacher = request.user.teacher_profile
    students= Student.objects.filter(department=teacher.department)
    
    
    #search bar
    query = request.GET.get('q')

    if query:
        students = Student.objects.filter(user__username__icontains=query)
    else:
        students = Student.objects.all()
    #__________
    
    return render (request, 'teachers/teacher_dashboard.html', {'students':students})


@login_required
def teacher_profile(request):
    teacher= request.user.teacher_profile
    return render(request, 'teachers/teacher_profile.html', {'teacher':teacher})
    

@login_required
def edit_teacher_profile(request):
    teacher= request.user.teacher_profile
    if request.method=="POST":
        form= TeacherForm(request.POST, instance= teacher)
        if form.is_valid():
            form.save()
            return redirect('teacher_dashboard')
    else:
        form= TeacherForm(instance=teacher)
    return render(request, 'teachers/edit_teacher_profile.html', {'form':form})


@login_required
def student_detail(request, id):
    student= Student.objects.get(id=id)
    return render (request, 'teachers/student_detail.html', {'student':student})