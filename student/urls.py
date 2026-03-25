from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse
from .views import student_login,student_profile,student_result,student_registration,check_result


urlpatterns = [
    path('student_profile/<int:id>/', student_profile, name='id_profile'),
    path('student_result/', student_result, name='result'),
    path('student_registration/', student_registration, name='student_registration'),
    path('check_result/<int:id>/', check_result, name='check_result'),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)