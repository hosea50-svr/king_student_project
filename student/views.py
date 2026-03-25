from django.shortcuts import render,redirect,get_object_or_404
from .models import StudentData,Result,Student
from . form import StudentProfile

# Create your views here.
def student_login(request):
    return render(request, 'studentlogin.html')

def student_result(request):
    return render(request, 'studentresult.html')

def student_registration(request):
    form = StudentProfile(request.POST or None)
    if form.is_valid():
        student = form.save()
        return redirect("id_profile", id=student.id )
    text = {'forms': form}
    return render(request, 'form.html', text)

def student_profile(request,id):
    student = get_object_or_404(StudentData,id=id)
    return render(request, 'studentprofile.html',{"student": student})

def check_result(request,id):
    student_id = get_object_or_404(Student,id=id)
    result = Result.objects.filter(student_id = student_id)
    return render(request, 'checkresult.html', {'results':result,'students':student_id})

