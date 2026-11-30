
from django import forms
from blogs.models import Category, Blog


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = '__all__'

class BlogPostsForm(forms.ModelForm):

    class Meta:
        model = Blog
        fields = ('title', 'category', 'featured_image','blog_body', 'short_description', 'status', 'is_featured', )
