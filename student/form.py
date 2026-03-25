from . models import StudentData
from django import forms

class StudentProfile(forms.ModelForm):
    class Meta:
       model = StudentData
       fields = ['first_name','last_name','age','state','course','marital_status']

       widget = {
           'date':forms.DateInput(attrs={'type':'date'})
       }