from django.shortcuts import render
from .models import Brand, Phone, Game, Country


# 🏠 Home
def home(request):
    return render(request, 'home.html')


# 🏷 Brands
def brands(request):
    data = Brand.objects.all()
    return render(request, 'brands.html', {'data': data})


# 🌍 Production Countries
def production_countries(request):
    data = Country.objects.all()
    return render(request, 'production_countries.html', {'data': data})


# 🎮 Games
def games(request):
    data = Game.objects.all()
    return render(request, 'games.html', {'data': data})


# 🌍 Countries
def countries(request):
    data = Country.objects.all()
    return render(request, 'countries.html', {'data': data})


# 📱 Sales (Phones)
def sales(request):
    data = Phone.objects.all()
    return render(request, 'sales.html', {'data': data})