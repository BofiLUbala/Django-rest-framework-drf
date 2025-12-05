from django.contrib import admin
from .models import Blog, Comment, Student

class BlogAdmin(admin.ModelAdmin):
    list_display = ('blog_title', 'model_body')
    search_fields = ('blog_title',)   # must be tuple/list

class CommentAdmin(admin.ModelAdmin):
    list_display = ('blog', 'comment')
    search_fields = ('comment',)      # must be tuple/list

class StudentAdmin(admin.ModelAdmin):
    list_display = ('age', 'name', 'home_group', 'country')  # no space
    search_fields = ('age', 'name', 'country')               # tuple/list

admin.site.register(Blog, BlogAdmin)
admin.site.register(Comment, CommentAdmin)
admin.site.register(Student, StudentAdmin)