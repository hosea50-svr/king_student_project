from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField( max_length=255)
    course = models.CharField(max_length=255)
    state = models.CharField(max_length=255)
    mobile = models.IntegerField()
    email = models.EmailField( max_length=254)
    created_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.name


class StudentResult(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name
    
class Subject(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Result(models.Model):
    student = models.ForeignKey(StudentResult, on_delete=models.CASCADE)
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