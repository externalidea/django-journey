from django import forms
from .models import Movie

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = ['title', 'description', 'release_date', 'country', 'rating', 'poster']
        
        widgets = {
            'release_date': forms.DateInput(attrs={'type': 'date'}),
        }