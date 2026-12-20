from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Registro del modelo Task en el admin de Django.
    Permite gestionar las tareas desde la interfaz de administración.
    """
    list_display = ('id', 'title', 'email', 'created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'email', 'description')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Información de la tarea', {
            'fields': ('title', 'email', 'description')
        }),
        ('Metadatos', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )