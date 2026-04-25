from django.urls import path
from school_app.views import *

urlpatterns = [
    path('', student, name="student"),
    path('add-student/', add_student, name="add_student"),
    path('teacher-list/', teacher, name="teacher"),
    path('add-teacher/',add_teacher, name="add_teacher"),
    path('exam-sub/',exam_sub, name="exam_sub"),
    path('add-exam-subject', exam_marks_add, name="exam_marks_add"),
]
