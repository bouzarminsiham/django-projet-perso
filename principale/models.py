from django.db import models

class Materiel(models.Model):
    # Identification
    # image_materiel = models.ImageField()

    numero_serie = models.CharField(max_length=100, unique=True)
    
    marque = models.CharField(max_length=50, default="Inconnu")

    modele = models.CharField(max_length=100)

    type_materiel = models.CharField(max_length=50)
    # Caractéristiques techniques
    # processeur = models.CharField(max_length=100, blank=True, null=True) #supprimer

    # ram = models.CharField(max_length=20, blank=True, null=True) #supprimer

    # stockage = models.CharField(max_length=50, blank=True, null=True) #supprimer

    caracteristiques = models.TextField(blank=True, null=True)

    # Dates importantes
    date_achat = models.DateField(blank=True, null=True)
    garantie_fin = models.DateField(blank=True, null=True)

    # utilisateur = models.CharField(max_length=100, blank=True, null=True)
    # service = models.CharField(max_length=100, blank=True, null=True)
    # emplacement = models.CharField(max_length=100, blank=True, null=True)


    def __str__(self):
        return f"{self.marque} {self.modele} ({self.numero_serie})"








