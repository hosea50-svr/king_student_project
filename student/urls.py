from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse
from .views import (student_login,student_profile,home_profile,register,
student_registration,check_result,about,contact
)

app_name  = 'student'
urlpatterns = [
    path('', about, name= 'about_school' ),
    # path('student_profile/', student_profile, name='id_profile'),
    path('student_profile/<int:id>/', student_profile, name='id_profile'),
    # path('student_result/', student_result, name='result'),
    path('student_registration/', student_registration, name='student_registration'),
    # path('check_result/<int:id>/', check_result, name='check_result'),
    path('check_result/', check_result, name='check_result'),
    path('logged_student/', home_profile, name='logged_students'),
    path("register/", register, name="register"),
    path('contact/', contact, name="contact")
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)