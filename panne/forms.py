from django import forms
from principale.models import Materiel
from .models import Panne
from accounts.models import CustomUser




class MaterielForm(forms.ModelForm):
    class Meta:
        model = Materiel
        fields = "__all__"

class ClientForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = "__all__"

class PanneForm(forms.ModelForm):
    class Meta:
        model = Panne
        fields = ["client", "materiel", "description", "statut", "priorite", "remarque_admin"]
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # rendre client et materiel readonly
        self.fields['client'].disabled = True
        self.fields['materiel'].disabled = True
        self.fields['description'].disabled = True



class PanneClientForm(forms.ModelForm):
    class Meta:
        model = Panne
        fields = ["materiel", "description", "priorite"]  # seulement ce que le client choisit
        labels = {
            "materiel": "Matériel concerné",
            "description": "Décrivez le problème",
            "priorite": "Niveau de priorité",
        }
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "Décrivez la panne..."}),
            "priorite": forms.Select(),
        }
