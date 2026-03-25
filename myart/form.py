from . models import Student
from django import forms

class StudentPagePost(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
       model = Student
       fields = ['name','course','start','end','password']

       widget = {
           'date':forms.DateInput(attrs={'type':'date'})
       }