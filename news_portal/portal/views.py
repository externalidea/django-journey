from django.shortcuts import render
from .models import News, Category
from django.shortcuts import get_object_or_404

def home_view(request):
    return render(request, 'portal/home.html' )

def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'portal/categories.html', {'categories': categories})

def page_view(request, slug): 
    category = get_object_or_404(Category, slug=slug)
    news_list = News.objects.filter(category=category)
    
    return render(request, 'portal/news_page.html', {
        'category': category,
        'news_list': news_list
    })
def news_default_view(request, slug):
    post = get_object_or_404(News, slug_news= slug)
    return render(request, 'portal/page.html', {'post':post})