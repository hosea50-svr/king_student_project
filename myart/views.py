from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from . models import Student,StudentResult,Result,Subject
from . form import Update,StudentPagePost
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
# Create your views here.
def greeting(request):
    return HttpResponse('<h1>this is a new project</h1>')

def home(request):
    student = StudentResult.objects.all()
    course = Result.objects.all()
    return render(request, 'home.html', {'students': student} )


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_staff:
                return redirect("myart:home")  # staff app url name
            else:
                return redirect("student:id_profile", id=user.id)  
                # student app url with id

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
        return redirect("home")

    return redirect("home")


def update_student(request, id):
    student = get_object_or_404(Result, id=id)
    form = Result(request.POST or None,student)
    if request.method == 'POST':
        form = Update(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = Update(instance=student) 
        return render(request, "updateform.html", {"form": form})

def timetable(request):
    return render(request, "timetable.html")


def student_result(request,id):
    student_id = get_object_or_404(StudentResult,id=id)
    result = Result.objects.filter(student_id = student_id)
    return render(request, 'resultpage.html', {'results':result,'students':student_id})
    