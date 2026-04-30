from django.urls import path
from . import views

urlpatterns = [
    # 🏠 Home
    path('', views.home, name='home'),

    # 🟡 Brand (1-to-Many)
    path('brands/', views.brands, name='brands'),
    path('production-countries/', views.production_countries, name='production_countries'),

    # 🟢 Many-to-Many
    path('games/', views.games, name='games'),
    path('countries/', views.countries, name='countries'),
    path('sales/', views.sales, name='sales'),
]