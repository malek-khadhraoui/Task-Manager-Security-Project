from django.contrib import admin
from .models import SecurityLog

@admin.register(SecurityLog)
class SecurityLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'date_action', 'utilisateur_concerne', 'action', 'adresse_ip')
    list_filter = ('action', 'date_action')
    search_fields = ('utilisateur_concerne', 'action', 'details', 'adresse_ip')
    readonly_fields = ('date_action',)
    ordering = ('-date_action',)
    
    fieldsets = (
        ('Événement de sécurité', {
            'fields': ('utilisateur_concerne', 'action', 'details')
        }),
        ('Information réseau', {
            'fields': ('adresse_ip',)
        }),
        ('Date', {
            'fields': ('date_action',)
        }),
    )