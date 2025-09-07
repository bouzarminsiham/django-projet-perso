from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),


    path('clients/', views.clients, name='clients'),
    path("clients/ajouter/", views.client_create, name="client_create"),
    path("clients/<int:pk>/modifier/", views.client_update, name="client_update"),
    path("clients/<int:pk>/supprimer/", views.client_delete, name="client_delete"),


    path('materiels/', views.materiels, name='materiels'),
    path("materiels/ajouter/", views.materiel_create, name="materiel_create"),
    path("materiels/<int:pk>/modifier/", views.materiel_update, name="materiel_update"),
    path("materiels/<int:pk>/supprimer/", views.materiel_delete, name="materiel_delete"),


    path('pannes/', views.pannes, name='pannes'),
    path("pannes/<int:pk>/modifier/", views.panne_update, name="panne_update"),
    path("pannes/<int:pk>/supprimer/", views.panne_delete, name="panne_delete"),


]
