from django.db import models
from accounts.models import CustomUser

class Task(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='tasks')
    titre = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    etat = models.BooleanField(default=False)  # False = à faire, True = terminée
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.titre} - {self.user.email}"
    
    class Meta:
        ordering = ['-date_creation']