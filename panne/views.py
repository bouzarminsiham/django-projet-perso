# from django.shortcuts import render, redirect
# from django.contrib import messages
# from .models import Panne
# from principale.models import Materiel
# from accounts.models import CustomUser
# from django.shortcuts import render, redirect, get_object_or_404
# from .forms import MaterielForm,ClientForm,PanneForm
# from django.http import JsonResponse
# from datetime import datetime





# def dashboard(request):
#     # Le context doit être DANS la fonction
#     context = {
#         'total_employes': CustomUser.objects.filter(role='employé').count(),
#         'total_materiels': Materiel.objects.count(),
#         'pannes_en_cours': Panne.objects.filter(statut='En cours').count(),
        #   'pannes_resolues': Panne.objects.filter(
        #                 statut='Résolu', 
        #                 date_signalement__month=datetime.now().month
        #             ).count(),
#         'pannes_recentes': Panne.objects.order_by('-date_declaration')[:5],
#     }
#     return render(request, "panne/dashboard.html", context) #ATTENTION


# #client
# def clients(request):
#     clients = CustomUser.objects.filter(role ='employé')  # Récupère tous les utilisateurs
#     return render(
#         request,
#         'panne/clients.html',
#         {'clients': clients}
#     )
# def client_create(request):
#     if request.method == "POST":
#         form = ClientForm(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Employé ajouté avec succès.")
#             return redirect("clients")
#         else:
#             messages.error(request, "Erreur : veuillez corriger le formulaire.")
#     else:
#         form = ClientForm()
#     return render(request, "panne/client_form.html", {"form": form})

# def client_update(request, pk):
#     client = get_object_or_404(CustomUser, pk=pk)
#     if request.method == "POST":
#         form = ClientForm(request.POST, instance=client)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Employé mis à jour avec succès.")
#             return redirect("clients")
#         else:
#             messages.error(request, "Erreur : veuillez corriger le formulaire.")
#     else:
#         form = ClientForm(instance=client)
#     return render(request, "panne/client_form.html", {"form": form})


# def client_delete(request, pk):
#     client = get_object_or_404(CustomUser, pk=pk)
#     if request.method == "POST":
#         client.delete()
#         messages.success(request, "Employé supprimé avec succès.")
#         return JsonResponse({"success": True})
#     messages.error(request, "Impossible de supprimer l'employé.")
#     return JsonResponse({"success": False}, status=400)



# #matériels
# def materiels(request) :
#     materiels = Materiel.objects.all()  
#     return render(
#             request,
#             'panne/materiels.html',
#             {'materiels': materiels}
#         )
# def materiel_create(request):
#     if request.method == "POST":
#         form = MaterielForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Matériel ajouté avec succès.")
#             return redirect("materiels")
#         else:
#             messages.error(request, "Erreur : veuillez corriger le formulaire.")
#     else:
#         form = MaterielForm()
#     return render(request, "panne/materiel_form.html", {"form": form})

# def materiel_update(request, pk):
#     materiel = get_object_or_404(Materiel, pk=pk)
#     if request.method == "POST":
#         form = MaterielForm(request.POST,request.FILES , instance=materiel) #ajout request.FILES pour les images
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Matériel mis à jour avec succès.")
#             return redirect("materiels")
#         else:
#             messages.error(request, "Erreur : veuillez corriger le formulaire.")
#     else:
#         form = MaterielForm(instance=materiel)
#     return render(request, "panne/materiel_form.html", {"form": form})
# #new_methode
# def materiel_delete(request, pk):
#     materiel = get_object_or_404(Materiel, pk=pk)
#     if request.method == "POST":
#         materiel.delete()
#         messages.success(request, "Matériel supprimé avec succès.")
#         return JsonResponse({"success": True})
#     messages.error(request, "Impossible de supprimer le matériel.")
#     return JsonResponse({"success": False}, status=400)



# #pannes
# def pannes (request) :
#     pannes = Panne.objects.all()  
#     return render(
#         request,
#         'panne/pannes.html',
#         {'pannes': pannes}
#     )
# def panne_update(request, pk):
#     panne = get_object_or_404(Panne, pk=pk)
#     if request.method == "POST":
#         form = PanneForm(request.POST, instance=panne)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "La panne a été mise à jour avec succès.")
#             return redirect("pannes")
#         else:
#             messages.error(request, "Erreur : veuillez corriger le formulaire.")
#     else:
#         form = PanneForm(instance=panne)
#     return render(request, "panne/panne_form.html", {"form": form})



# def panne_delete(request, pk):
#     panne = get_object_or_404(Panne, pk=pk)
#     if request.method == "POST":
#         panne.delete()
#         messages.success(request, "La panne a été supprimée avec succès.")
#         return JsonResponse({"success": True})
#     messages.error(request, "Impossible de supprimer la panne.")
#     return JsonResponse({"success": False}, status=400)

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Panne
from principale.models import Materiel
from accounts.models import CustomUser
from django.shortcuts import render, redirect, get_object_or_404
from .forms import MaterielForm,ClientForm,PanneForm
from django.http import JsonResponse
from datetime import datetime


def dashboard(request):
    context = {
        'total_employes': CustomUser.objects.filter(role='employé').count(),
        'total_materiels': Materiel.objects.count(),
        'pannes_en_cours': Panne.objects.filter(statut='en_cours').count(),
        # Correction : utiliser date_signalement au lieu de date_resolution
        'pannes_resolues': Panne.objects.filter(
            statut='Résolu', 
            date_signalement__month=datetime.now().month
        ).count(),
        'pannes_recentes': Panne.objects.order_by('-date_signalement')[:5],
    }
    return render(request, "panne/dashboard.html", context)


# client
def clients(request):
    clients = CustomUser.objects.filter(role='employé')
    return render(request, 'panne/clients.html', {'clients': clients})


def client_create(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employé ajouté avec succès.")
            return redirect("clients")
        else:
            messages.error(request, "Erreur : veuillez corriger le formulaire.")
    else:
        form = ClientForm()
    return render(request, "panne/client_form.html", {"form": form})


def client_update(request, pk):
    client = get_object_or_404(CustomUser, pk=pk)
    if request.method == "POST":
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            messages.success(request, "Employé mis à jour avec succès.")
            return redirect("clients")
        else:
            messages.error(request, "Erreur : veuillez corriger le formulaire.")
    else:
        form = ClientForm(instance=client)
    return render(request, "panne/client_form.html", {"form": form})


def client_delete(request, pk):
    client = get_object_or_404(CustomUser, pk=pk)
    if request.method == "POST":
        client.delete()
        messages.success(request, "Employé supprimé avec succès.")
        return JsonResponse({"success": True})
    messages.error(request, "Impossible de supprimer l'employé.")
    return JsonResponse({"success": False}, status=400)


# matériels
def materiels(request):
    materiels = Materiel.objects.all()
    return render(request, 'panne/materiels.html', {'materiels': materiels})


def materiel_create(request):
    if request.method == "POST":
        form = MaterielForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Matériel ajouté avec succès.")
            return redirect("materiels")
        else:
            messages.error(request, "Erreur : veuillez corriger le formulaire.")
    else:
        form = MaterielForm()
    return render(request, "panne/materiel_form.html", {"form": form})


def materiel_update(request, pk):
    materiel = get_object_or_404(Materiel, pk=pk)
    if request.method == "POST":
        form = MaterielForm(request.POST, request.FILES, instance=materiel)
        if form.is_valid():
            form.save()
            messages.success(request, "Matériel mis à jour avec succès.")
            return redirect("materiels")
        else:
            messages.error(request, "Erreur : veuillez corriger le formulaire.")
    else:
        form = MaterielForm(instance=materiel)
    return render(request, "panne/materiel_form.html", {"form": form})


def materiel_delete(request, pk):
    materiel = get_object_or_404(Materiel, pk=pk)
    if request.method == "POST":
        materiel.delete()
        messages.success(request, "Matériel supprimé avec succès.")
        return JsonResponse({"success": True})
    messages.error(request, "Impossible de supprimer le matériel.")
    return JsonResponse({"success": False}, status=400)


# pannes
def pannes(request):
    pannes = Panne.objects.all()
    return render(request, 'panne/pannes.html', {'pannes': pannes})


def panne_update(request, pk):
    panne = get_object_or_404(Panne, pk=pk)
    if request.method == "POST":
        form = PanneForm(request.POST, instance=panne)
        if form.is_valid():
            form.save()
            messages.success(request, "La panne a été mise à jour avec succès.")
            return redirect("pannes")
        else:
            messages.error(request, "Erreur : veuillez corriger le formulaire.")
    else:
        form = PanneForm(instance=panne)
    return render(request, "panne/panne_form.html", {"form": form})


def panne_delete(request, pk):
    panne = get_object_or_404(Panne, pk=pk)
    if request.method == "POST":
        panne.delete()
        messages.success(request, "La panne a été supprimée avec succès.")
        return JsonResponse({"success": True})
    messages.error(request, "Impossible de supprimer la panne.")
    return JsonResponse({"success": False}, status=400)