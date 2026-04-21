from django.db import models

# Create your models here.
class StudentData(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    Last_school_result= models.FileField(upload_to=None, max_length=100)
    state = models.CharField(max_length=150)
    course = models.CharField(max_length=200, null = True)
    department = models.CharField(max_length=200, null = True)
    MARITAL_STATUS =[
        ('SINGLE','SINGLE'),
        ('MARRIED','Married'),
        ('DIVORCED','Divorced'),
    ]
    marital_status = models.CharField(max_length=10, choices=MARITAL_STATUS)

    def __str__(self):
        return self.first_name

class Student(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
    
class Subject(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    score = models.IntegerField()
    score_2 = models.IntegerField()
    score_exams = models.IntegerField()

    def total(self):
        return self.score + self.score_2 + self.score_exams
    def grade(self):
        total = self.total()
        if total >= 70:
            return 'A'
        elif total >= 60:
            return 'B'
        elif total >= 50:
            return 'C'
        elif total >= 60:
            return 'D'
        elif total >= 60:
            return 'E'
        else:
            return 'F'
    def comment(self):
        total = self.total()
        if total >= 70:
            return 'Excellent'
        elif total >= 60:
            return 'Very Good'
        elif total >= 50:
            return 'Good'
        elif total >= 60:
            return 'Fair'
        elif total >= 60:
            return 'Pass'
        else:
            return 'Fail'

    def __str__(self):
        return f'{self.student.name} -  {self.subject}'
    

from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE)

    matric_number = models.CharField(max_length=20)
    department = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    LGA = models.CharField(max_length=100)
    level = models.CharField(max_length=20)
    phone = models.CharField(max_length=15)
    profile_picture = models.ImageField(upload_to="profiles/", blank=True, null=True)

    # def __str__(self):
    #     return self.user.username