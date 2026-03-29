from django.urls import path 
from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.homepage),
    path('about/', views.about),
    path('<slug:slug>', views.posts_page, name="page"),
    path('/posts', views.posts_list, name = "list")
]
