from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from . models import Student
from . form import StudentPagePost
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.
def greeting(request):
    return HttpResponse('<h1>this is a new project</h1>')

def home(request):
    student = Student.objects.all()
    return render(request, 'home.html', {'students': student})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")  # change to your page
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

@login_required
def dashboard(request):
    return render(request, "home.html")

def form(request):
    form = StudentPagePost(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("form")
    text = {'forms': form}
    return render(request, 'form.html', text)

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.delete()
        return redirect("home")  # change to your list page name

    return redirect("home")


def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentPagePost(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect("home") 
    return render(request, "updateform.html", {"form": form})

def student_result(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, "resultpage.html", {'students': student})
    