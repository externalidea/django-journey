from django.shortcuts import render
from .models import Post

def homepage(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def posts_list(request):
    posts = Post.objects.all().order_by('-date')
    return render(request, 'app/posts_list.html', { 'posts': posts })

