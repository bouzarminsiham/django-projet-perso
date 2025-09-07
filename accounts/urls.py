from django.urls import path
from . import views  # importe tes vues depuis views.py

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('accueil/', views.espace_client, name='accueil'),

    path("accueil/profil/", views.profil_client, name="profil_client"),
    path("accueil/consulter/", views.mes_pannes, name="mes_pannes"),
    path("accueil/declarer/", views.nouvelle_panne, name="nouvelle_panne"),
    path('accueil/pannes/modifier/<int:pk>/', views.modifier_panne, name='modifier_panne'),

 
]