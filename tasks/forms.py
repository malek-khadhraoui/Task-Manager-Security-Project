from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['titre', 'description', 'etat']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre de la tâche'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Description détaillée...'}),
            'etat': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_titre(self):
        titre = self.cleaned_data.get('titre')
        if len(titre) < 3:
            raise forms.ValidationError('Le titre doit contenir au moins 3 caractères.')
        if len(titre) > 200:
            raise forms.ValidationError('Le titre est trop long (maximum 200 caractères).')
        return titre