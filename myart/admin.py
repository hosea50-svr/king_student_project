from django.contrib import admin
from . import models

admin.site.register(models.Student)
admin.site.register(models.StudentResult)
admin.site.register(models.Result)
admin.site.register(models.Subject)
