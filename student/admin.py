from django.contrib import admin
from .models import Student
# Register your models here.

@admin.register(Student)
class Student_manager(admin.ModelAdmin):
    list_display=['first_name', 'last_name', 'phone']
    search_fields=['last_name', 'last_name', 'phone']
    list_filter=['last_name']

    class Meta:
        verbose_name_plural='Students'
    