from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=75)
    slug = models.SlugField(default='default-category', null=True, blank=True)

    def __str__(self):
        return self.name
    
class News(models.Model):

    title = models.CharField(max_length=50)
    body = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    img = models.ImageField(default='fallback.jpg', blank=True)
    slug_news = models.SlugField(default='default-slug', null=True, blank=True)
    
    def __str__(self):
        return self.title


