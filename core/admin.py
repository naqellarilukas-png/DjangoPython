from django.contrib import admin
from .models import Subject,StudySession

# Register your models here.
admin.site.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("id","name")
    search_fields = ("name",)
    
admin.site.register(StudySession)
class StudySessionAdmin(admin.ModelAdmin):
    list_display = ("id","subject","date")
