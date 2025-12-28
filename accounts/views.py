from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import CustomUser
from panne.models import Panne

from django.contrib.auth.decorators import login_required



def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirection selon le rôle
            if user.role == "admin":
                return redirect("/panne/dashboard")  # page admin
                # return redirect("/admin/")  
            else:
                return redirect("/accounts/accueil/")  # page client ATTENTION
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect")
    return render(request, "accounts/connexion.html")



def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        full_name = request.POST.get("full_name")
        phone = request.POST.get("phone")
        service = request.POST.get("service")


        # Vérifie que les mots de passe correspondent
        if password1 != password2:
            messages.error(request, "Les mots de passe ne correspondent pas")
            return render(request, "accounts/inscription.html")
        
        #Vérifier si l’email est déjà utilisé
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Cet email est déjà utilisé")
            return render(request, "accounts/inscription.html")


        # Vérifie que le nom d'utilisateur n'existe pas déjà
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Nom d'utilisateur déjà pris")
            return render(request, "accounts/inscription.html")

        # Création de l'utilisateur avec create_user pour hasher le mot de passe
        CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password1,  # important : ne jamais assigner password directement
            full_name=full_name,
            phone=phone,
            service=service
        )

        messages.success(request, "Compte créé avec succès")
        return redirect("/accounts/login/")

    return render(request, "accounts/inscription.html")



def logout_view(request):
    logout(request)
    return redirect("/accounts/login/")


@login_required(login_url='login')
def espace_client (request) :
    if request.user.role != 'employé': # pas necessaire , non?
        return redirect('login')  # ou une page d'erreur
    return render(request, 'accounts/espace_client.html')





from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required(login_url='login')
def profil_client(request):
    user = request.user

    # sécurité : ne laisser accéder que les clients
    if user.role != 'employé':
        return redirect('login')

    if request.method == "POST":
        # Si changement mot de passe
        if 'change_password' in request.POST:
            new_password = request.POST.get("new_password")
            confirm_password = request.POST.get("confirm_password")

            if not new_password:
                messages.error(request, "Le nouveau mot de passe ne peut pas être vide.")
            elif new_password != confirm_password:
                messages.error(request, "Les mots de passe ne correspondent pas.")
            else:
                user.set_password(new_password)
                user.save()
                messages.success(request, "Mot de passe mis à jour ✅")
                return redirect('login')  # l'utilisateur devra se reconnecter

        # Sinon, mise à jour des champs modifiables
        else:
            user.full_name = request.POST.get("full_name")
            user.phone = request.POST.get("phone")
            user.service = request.POST.get("service")
            user.poste = request.POST.get("poste")
            user.save()
            messages.success(request, "Profil mis à jour ✅")
            return redirect('profil_client')

    return render(request, "accounts/profil_client.html")










# afficher mes pannes
@login_required(login_url='login')
def mes_pannes(request):
    pannes = Panne.objects.filter(client=request.user).order_by('-date_signalement')
    return render(request, 'accounts/mes_pannes.html', {'pannes': pannes})




# ajouter une panne

from panne.forms import PanneClientForm

@login_required(login_url="login")
def nouvelle_panne(request):
    if request.method == "POST":
        form = PanneClientForm(request.POST)
        if form.is_valid():
            panne = form.save(commit=False)
            panne.client = request.user  # on associe automatiquement au client connecté
            panne.save()
            messages.success(request, "Votre panne a été déclarée avec succès ✅") # il  s affiche en login
            return redirect("mes_pannes")
    else:
        form = PanneClientForm()
    
    return render(request, "accounts/nouvelle_panne.html", {"form": form})










from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from panne.models import Panne



@login_required
def modifier_panne(request, pk):
    panne = get_object_or_404(Panne, pk=pk, client=request.user)
    
    if panne.statut != 'nouvelle':
        messages.error(request, "Seules les pannes avec statut 'Nouvelle' peuvent être modifiées.")
        return redirect('mes_pannes')

    if request.method == "POST":
        form = PanneClientForm(request.POST, instance=panne)
        if form.is_valid():
            form.save()
            messages.success(request, "Panne modifiée avec succès ✅")
            return redirect('mes_pannes')
    else:
        form = PanneClientForm(instance=panne)

    return render(request, 'accounts/modifier_panne.html', {'form': form})




