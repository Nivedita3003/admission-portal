from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display  = ('full_name', 'email', 'course', 'submitted_at')
    search_fields = ('full_name', 'email', 'course')
    list_filter   = ('course',)
