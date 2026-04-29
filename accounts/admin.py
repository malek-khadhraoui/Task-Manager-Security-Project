from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    list_display = ('id', 'email', 'username', 'prenom', 'nom', 'role', 'statut', 'date_creation', 'is_active')
    list_filter = ('role', 'statut', 'is_active', 'date_creation')
    search_fields = ('email', 'username', 'prenom', 'nom')
    ordering = ('-date_creation',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Informations supplémentaires', {
            'fields': ('nom', 'prenom', 'role', 'statut'),
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations supplémentaires', {
            'fields': ('email', 'nom', 'prenom', 'role', 'statut'),
        }),
    )

admin.site.register(CustomUser, CustomUserAdmin)