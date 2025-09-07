from django.db import models
from django.conf import settings
# from principale.models import Materiel


class Panne(models.Model):
    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    materiel = models.ForeignKey('principale.Materiel', on_delete=models.CASCADE)  # lien direct vers la table matériel
    description = models.TextField()
    
    PRIORITE_CHOICES = [
        ('faible', 'Faible'),
        ('moyenne', 'Moyenne'),
        ('haute', 'Haute'),
    ]
    priorite = models.CharField(max_length=10, choices=PRIORITE_CHOICES, default='moyenne')
    
    STATUT_CHOICES = [
        ('nouvelle', 'Nouvelle'),
        ('en_cours', 'En cours'),
        ('resolue', 'Résolue'),
    ]
    statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='nouvelle')
    
    date_signalement = models.DateTimeField(auto_now_add=True)

    remarque_admin = models.TextField(blank=True, null=True)  # 👈 nouveau champ

    # date_maj = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"Panne {self.materiel.numero_serie} ({self.statut})"
