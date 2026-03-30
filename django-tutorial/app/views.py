from django.shortcuts import render
from .models import Post
from django.contrib.auth.decorators import login_required

def homepage(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def posts_list(request):
    posts = Post.objects.all().order_by('-date')
    return render(request, 'app/posts_list.html', { 'posts': posts })

def posts_page(request,slug):
    post = Post.objects.get(slug=slug)
    return render(request, 'app/post_page.html',{'post':post})

@login_required(login_url = "/users/login/")
def post_new(request):
    return render(request, 'app/post_new.html')
