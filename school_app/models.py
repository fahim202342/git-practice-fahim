from django.db import models

# Create your models here.
class StudentModel(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    email = models.EmailField()
    admission_date = models.DateField()


class TeacherModel(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    email = models.EmailField()


class ExamModel(models.Model):
    subject = models.CharField(max_length=100)
    date = models.DateField()
    total_marks = models.IntegerField()


    # def __str__(self):
    #     return f'{self.name}'
