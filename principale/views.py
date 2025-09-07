
# Create your views here.
# from django.http import HttpResponse

# def home(request):
#     return HttpResponse("Bienvenue sur l'app Principale !")


from django.shortcuts import render
from .models import Materiel
from panne.models import Panne

def home(request):
    return render(request, 'principale/home.html')

# def search(request):
#     query = request.GET.get('query', '')
#     # ici tu pourrais filtrer des objets selon la recherche
#     results = Materiel.objects.filter(numero_serie = query)
#     historique = query.interventions.all()  
#     # remplacer par ta logique réelle
#     return render(request, 'principale/search.html', {'results': results, 'query': query}


# def search(request):
#     query = request.GET.get('query', '').strip()
    
#     # On essaie de récupérer le matériel correspondant
#     try:
#         materiel = Materiel.objects.get(numero_serie=query)
#         results = [materiel]  # pour garder une liste
#         historique = materiel.panne.all()
#     except Materiel.DoesNotExist:
#         results = []
#         historique = []
    
#     return render(
#         request,
#         'principale/search.html',
#         {
#             'results': results,
#             'query': query,
#             'historique': historique
#         }
#     )

def search(request):
    query = request.GET.get('query', '').strip()
    
    materiels = Materiel.objects.filter(numero_serie=query)
    historique = Panne.objects.filter(materiel__numero_serie=query)

    return render(
        request,
        'principale/search.html',
        {
            'results': materiels,
            'query': query,
            'historique': historique
        }
    )

