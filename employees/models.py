from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_id=models.IntegerField(max_length=20)
    emp_name=models.CharField(max_length=100)
    designition=models.CharField(max_length=100)
    
    def __str__(self):
        return self.emp_name