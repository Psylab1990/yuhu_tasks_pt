from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """
    Serializador para la API pública de tareas.
    """
    class Meta:
        model = Task
        fields = ['id', 'title', 'email', 'description', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']