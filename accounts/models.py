from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Administrateur'),
        ('employé', 'Employé'), #Employé
    ]
    


    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='employé')
    full_name = models.CharField(max_length=150, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    # address = models.TextField(blank=True, null=True) #devenir servie ave possibilité de choix multiple des services
    service = models.CharField(max_length=100, blank=True, null=True)
    poste = models.CharField(max_length=100, blank=True, null=True)




    def save(self, *args, **kwargs):
        # Affecte le rôle admin seulement si superuser
        if self.is_superuser:
            self.role = 'admin'
        elif not self.role:
            self.role = 'employé'  #employé
        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.username} ({self.role})"
