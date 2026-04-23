from urllib import request

from django.shortcuts import render, redirect
from django.http import HttpResponse
from students.models import Student
from django.contrib.auth.decorators import login_required
from accounts.forms import UserUpdateForm
from teachers.forms import TeacherForm
from students.models import Student


@login_required
def teacher_dashboard(request):
    if request.user.role != 'teacher':
        return redirect('login')

    teacher = request.user.teacher_profile

    base_students = Student.objects.filter(department=teacher.department)

    approved = base_students.filter(is_approved=True)
    pending = base_students.filter(is_approved=False)

    query = request.GET.get('q')

    if query:
        approved = approved.filter(user__username__icontains=query)

    return render(request, 'teachers/teacher_dashboard.html', {'students': approved, 'pending': pending
    })

@login_required
def teacher_profile(request):
    teacher= request.user.teacher_profile
    return render(request, 'teachers/teacher_profile.html', {'teacher':teacher})
    

@login_required
def edit_teacher_profile(request):
    user=request.user
    teacher= request.user.teacher_profile
    
    if request.method=="POST":
        user_form= UserUpdateForm(request.POST, instance=user)
        teacher_form= TeacherForm(request.POST, instance= teacher)
        if user_form.is_valid() and teacher_form.is_valid():
            user_form.save()
            teacher_form.save()
            return redirect('teacher_dashboard')
    else:
        user_form= UserUpdateForm(instance= user)
        teacher_form= TeacherForm(instance=teacher)
    return render(request, 'teachers/edit_teacher_profile.html', {'user_form':user_form, 'teacher_form':teacher_form})


@login_required
def student_detail(request, id):
    student= Student.objects.get(id=id)
    return render (request, 'teachers/student_detail.html', {'student':student})

@login_required
def approve_student(rqeuest, id):
    student= Student.objects.get(id=id)
    student.is_approved=True
    student.save()
    return redirect('teacher_dashboard')

@login_required
def reject_student(request, id):
    student= Student.objects.get(id=id)
    student.user.delete()
    return redirect('teacher_dashboard')