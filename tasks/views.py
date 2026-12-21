from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Task
from .serializers import TaskSerializer
from .tasks import send_task_notification, send_task_deletion_notification


@api_view(['GET', 'POST'])
def api_tasks(request):
    """
    GET  /api/tasks  → Devuelve la lista de tareas.
    POST /api/tasks  → Crea una nueva tarea.
    """
    if request.method == 'GET':
        tasks = Task.objects.all().order_by('-created_at')
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            task = serializer.save()
            send_task_notification.delay(task.id, "creada")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def api_task_detail(request, pk):
    """
    GET    /api/tasks/{id}  → Obtiene una tarea específica.
    PUT    /api/tasks/{id}  → Actualiza la tarea con ese ID.
    DELETE /api/tasks/{id}  → Elimina la tarea con ese ID.
    """
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response(
            {'error': 'Tarea no encontrada'},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = TaskSerializer(task)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TaskSerializer(task, data=request.data, partial=True)
        if serializer.is_valid():
            task = serializer.save()
            send_task_notification.delay(task.id, "actualizada")
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        # Guardar datos ANTES de eliminar (porque después ya no existen)
        task_title = task.title
        task_email = task.email

        # Disparar notificación asíncrona de eliminación (BONUS)
        send_task_deletion_notification.delay(task_title, task_email)

        # Ahora sí, eliminar la tarea
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


def task_list_html(request):
    """Interfaz HTML sencilla para el gestor de tareas."""
    return render(request, 'tasks/index.html')