from django.db import models

# Create your models here.
class Blog(models.Model):
    blog_title=models.CharField(max_length=200)
    model_body=models.TextField()
    def __self__(self):
        return self.blog_title
class Comment(models.Model):
    blog=models.ForeignKey(Blog,on_delete=models.CASCADE,related_name='comment')
    comment=models.TextField()
    
    def __str__(self):
        return f"{self.blog}-{self.comment[:20]}"
    
    
    ## learning part 

class CommonInfo(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()

    class Meta:
        abstract = True


class Student(CommonInfo):
    home_group = models.CharField(max_length=5)
    country=models.CharField(max_length=200)