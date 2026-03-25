from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField( max_length=255)
    course = models.CharField(max_length=255)
    start = models.DateField(max_length=255)
    end = models.DateField(max_length=20)
    password = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.name