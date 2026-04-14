from . models import Result,Student
from django import forms

class StudentPagePost(forms.ModelForm):
    # password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
       model = Student
       fields = ['name','course','state','mobile','email']

       widget = {
           'date':forms.DateInput(attrs={'type':'date'})
       }

class Update(forms.ModelForm):
    class Meta:
        model = Result
        fields = ['student','subject','score','score_2','score_exams']