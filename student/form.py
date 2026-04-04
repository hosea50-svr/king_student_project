from . models import StudentData
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class StudentProfile(forms.ModelForm):
    class Meta:
       model = StudentData
       fields = ['first_name','last_name','age','state','course','marital_status']

       widget = {
           'date':forms.DateInput(attrs={'type':'date'})
       }

class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(
        max_length=150,
        help_text='',
        widget=forms.TextInput(attrs={'class':"form-control"})
    )
    password1 = forms.CharField(
        help_text='',
        widget=forms.PasswordInput(attrs={'class':'form-control'})
    )
    password2 = forms.CharField(
        help_text='',
        widget=forms.PasswordInput(attrs={'class':'form-control'})
    )
    class Meta:
        model = User
        fields = ['username','password1','password2']
