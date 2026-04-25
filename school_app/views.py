from django.shortcuts import render, redirect
from school_app.models import *

def student(request):
    students = StudentModel.objects.all()
    context = {
        "students" : students
    }
    return render(request, 'student-list.html', context)


def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        admission_date = request.POST.get('admission_date')

        StudentModel.objects.create(
            name = name,
            email = email,
            address = address,
            admission_date = admission_date
        )
        return redirect('student')
    return render(request, "add-student.html")


def teacher(request):
    teachers = TeacherModel.objects.all()
    context = {
        "teachers" : teachers
    }
    return render(request, "teacher-list.html", context)

def add_teacher(request):
    if request.method == "POST":
        name = request.POST.get('name')
        address = request.POST.get('address')
        email = request.POST.get('email')

        TeacherModel.objects.create(
            name = name,
            address = address,
            email = email
        )
        return redirect('teacher')
    return render(request, "add-teacher.html")


def exam_sub(request):
    exams = ExamModel.objects.all()

    context = {
        "exams" : exams
    }
    return render(request, 'exam-sub.html', context)

def exam_marks_add(request):
    if request.method == "POST":
        subject = request.POST.get('subject')
        date = request.POST.get('date')
        total_marks = request.POST.get('total_marks')

        ExamModel.objects.create(
            subject = subject,
            date = date,
            total_marks = total_marks
        )
        return redirect('exam_sub')
    return render(request, 'add-exam-marks.html')