from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'titre', 'user', 'etat', 'date_creation', 'date_modification')
    list_filter = ('etat', 'date_creation', 'user')
    search_fields = ('titre', 'description', 'user__email')
    readonly_fields = ('date_creation', 'date_modification')
    ordering = ('-date_creation',)
    
    fieldsets = (
        ('Informations de la tâche', {
            'fields': ('titre', 'description', 'etat')
        }),
        ('Propriétaire', {
            'fields': ('user',)
        }),
        ('Dates', {
            'fields': ('date_creation', 'date_modification'),
            'classes': ('collapse',)
        }),
    )