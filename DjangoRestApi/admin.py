from django.contrib import admin
from .models import Student

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'name', 'age', 'course')
    search_fields = ('name', 'course')
    list_filter = ('age', 'course')
admin.site.register(Student, StudentAdmin)
