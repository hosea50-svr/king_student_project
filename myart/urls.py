from django.urls import path, include
from django.http import HttpResponse
# from views import greeting 
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = "myart"

urlpatterns = [
    path('form/', views.form, name = 'form'),
    # path('student/', views.dashboard, name='student'),
    path("", views.login_view, name="login"),
    path("home/", views.home, name="home"),
    path("timetable/", views.timetable, name="timetable"),
    path("delete/<int:id>/", views.delete_student, name="delete_student"),
    path("update/<int:id>/", views.update_student, name="update_student"),
    path("result/<int:id>/", views.student_result, name="student_result"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)