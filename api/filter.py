import django_filters
from Blog.models import Blog,Comment

class BlogFIlter(django_filters.FilterSet):
    blog_title=django_filters.CharFilter(field_name='blog_title',lookup_expr='iexact')
    blg_body=django_filters.CharFilter(field_name='model_body',lookup_expr='icontains')
    id=django_filters.RangeFilter(field_name='id')
    class Meta:
        model=Blog
        fields=['blog_title','model_body','id']
class CommentFilter(django_filters.CharFilter):
    
    class Meta:
        model=Comment
        fields=['blog','comment']
    