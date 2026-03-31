
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name="home"),
    path('categories/', views.categories_view, name = "categories"),
    path('<slug:slug>/', views.page_view, name = "category_news"),
    path('news/<slug:slug>/', views.news_default_view, name = "news_detail")
]
