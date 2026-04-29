from django.db import models

class SecurityLog(models.Model):
    utilisateur_concerne = models.CharField(max_length=150)
    action = models.CharField(max_length=255)
    date_action = models.DateTimeField(auto_now_add=True)
    adresse_ip = models.GenericIPAddressField()
    details = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.date_action} - {self.utilisateur_concerne} - {self.action}"
    
    class Meta:
        ordering = ['-date_action']