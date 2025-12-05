from rest_framework import serializers
from .models import Blog,Comment

## comment Serializers

class CommentSerializer(serializers.ModelSerializer):
    
    class Meta:
        model=Comment
        fields='__all__'
        

class BlogSerializer(serializers.ModelSerializer):
    ## fetch all comment fro blog serializer to be shown on blog seriazer
    comment=CommentSerializer(many=True, read_only=True)
    class Meta:
        model=Blog
        fields='__all__'
        