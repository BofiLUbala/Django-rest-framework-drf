from django.contrib import admin
from .models import Employee

# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display=('emp_id', 'emp_name', 'designition'
                  )
    search_fields=('emp_name', 'designition'
                   )
admin.site.register(Employee, EmployeeAdmin)