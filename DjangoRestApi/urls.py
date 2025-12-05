from django.urls import path
from .views import student
from django.contrib import admin

urlpatterns = [
    ##web endpoint for student
    path('', student, name='student'),
     path('admin/', admin.site.urls),
     ## api endpont for student
    
]