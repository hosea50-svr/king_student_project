from django.shortcuts import render,redirect,get_object_or_404
from .models import StudentData,Student,StudentProfile
from . form import StudentProfile, CustomUserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login
from django.contrib.auth.forms import UserCreationForm
from myart.models import Result,StudentResult
from django.contrib import messages

# Create your views here.
def student_login(request):
    return render(request, 'studentlogin.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        messages.success(request, "Message sent successfully!")
    return render(request, 'contact.html')

# def student_result(request):
#     return render(request, 'studentresult.html')

def student_registration(request):
    form = StudentProfile(request.POST or None)
    if form.is_valid():
        student = form.save()
        return redirect("id_profile", id=student.id )
    text = {'forms': form}
    return render(request, 'form.html', text)

@login_required
def student_profile(request,id):
    student = get_object_or_404(StudentData,id=id)
    return render(request, 'studentprofile.html',{"student": student})

def check_result(request):
    return render(request, 'checkresult.html')

# def check_result(request,id):
#     student_id = get_object_or_404(StudentResult,id=id)
#     result = Result.objects.filter(student_id = student_id)
#     return render(request, 'resultpage.html', {'results':result,'students':student_id})

@login_required
def home_profile(request):
    return render(request, 'loggedprofile.html')

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()            
            return redirect("logged_students")  
    else:
        form = CustomUserCreationForm()
    return render(request, "user.html", {"form": form})


# def back_to_login(request):
#     return redirect("myart:login")