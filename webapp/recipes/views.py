from django.shortcuts import render
from .models import Recipe

# Create your views here.

def recipes_list(request):
    recipes = Recipe.objects.all()
    return render(request, 'recipes/recipes_list.html', {'recipes': recipes})