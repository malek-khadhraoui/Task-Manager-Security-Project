from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    nom = models.CharField(max_length=100, blank=True)
    prenom = models.CharField(max_length=100, blank=True)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, default='user')  # 'user' or 'admin'
    statut = models.CharField(max_length=20, default='actif')  # 'actif' or 'desactive'
    date_creation = models.DateTimeField(auto_now_add=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'nom', 'prenom']
    
    def __str__(self):
        return f"{self.email} ({self.role})"
    
    def is_admin_user(self):
        return self.role == 'admin' and self.statut == 'actif'