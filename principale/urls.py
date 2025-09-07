# principale/urls.py
from django.urls import path
from . import views  # importe tes vues depuis views.py

urlpatterns = [
    path('', views.home, name='home'),  # page d'accueil de ton app
    path('search/', views.search, name='search'),
 
]
