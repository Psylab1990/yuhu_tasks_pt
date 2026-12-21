from celery import shared_task


@shared_task(bind=True, max_retries=3)
def send_task_notification(self, task_id, action):
    """
    Envía notificación asíncrona cuando una tarea es CREADA o ACTUALIZADA.
    Reintenta hasta 3 veces con 60s de espera en caso de error.
    """
    try:
        from django.core.mail import send_mail
        from django.conf import settings
        from .models import Task

        # Buscar la tarea en BD
        try:
            task = Task.objects.get(pk=task_id)
        except Task.DoesNotExist:
            print(f'⚠️ Tarea {task_id} no existe. Omite notificación.')
            return f'Tarea {task_id} no encontrada'

        subject = f'Tarea {action}: {task.title}'
        message = (
            f'Hola,\n\n'
            f'Se ha {action.upper()} una tarea en el sistema Yuhu:\n\n'
            f'Título: {task.title}\n'
            f'Email asociado: {task.email}\n'
            f'Descripción: {task.description}\n\n'
            f'Saludos,\n'
            f'Sistema Yuhu'
        )

        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[task.email],
            fail_silently=False,
        )
        print(f'✅ Notificación de "{action}" enviada a {task.email}')
        return f'Notificación enviada a {task.email}'

    except Exception as exc:
        print(f'❌ Error al enviar correo: {exc}')
        raise self.retry(exc=exc, countdown=60)


@shared_task(bind=True, max_retries=3)
def send_task_deletion_notification(self, task_title, task_email):
    """
    Envía notificación asíncrona cuando una tarea es ELIMINADA.
    Bonus: la eliminación también es una acción.
    Reintenta hasta 3 veces con 60s de espera en caso de error.
    """
    try:
        from django.core.mail import send_mail
        from django.conf import settings

        subject = f'Tarea eliminada: {task_title}'
        message = (
            f'Hola,\n\n'
            f'Se ha ELIMINADO una tarea del sistema:\n\n'
            f'Título: {task_title}\n'
            f'Email asociado: {task_email}\n\n'
            f'Si esta acción no fue realizada por ti, '
            f'contacta al administrador.\n\n'
            f'Saludos,\n'
            f'Sistema Yuhu'
        )

        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[task_email],
            fail_silently=False,
        )
        print(f'✅ Notificación de eliminación enviada a {task_email}')
        return f'Notificación enviada a {task_email}'

    except Exception as exc:
        print(f'❌ Error al enviar correo de eliminación: {exc}')
        raise self.retry(exc=exc, countdown=60)