from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3)
def send_task_notification(self, task_id, action):
    """
    Envía un correo asíncrono al email registrado en la tarea.
    Se ejecuta cuando se crea o actualiza una tarea.
    """
    from .models import Task  # Import local para evitar circular import

    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        logger.warning(f'Tarea {task_id} no existe, se omite la notificación.')
        return

    subject = f"🔔 Tarea {action}: {task.title}"
    message = (
        f"Hola,\n\n"
        f"Tu tarea '{task.title}' ha sido {action} exitosamente.\n\n"
        f"📝 Descripción:\n{task.description}\n\n"
        f"🕒 Última actualización: {task.updated_at.strftime('%d/%m/%Y %H:%M')}\n\n"
        f"Saludos,\n"
        f"El equipo de Yuhu"
    )

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[task.email],
            fail_silently=False,
        )
        logger.info(f'Correo de notificación enviado a {task.email}')
    except Exception as exc:
        logger.error(f'Error al enviar correo: {exc}')
        # Reintentar hasta 3 veces con espera de 60 segundos
        raise self.retry(exc=exc, countdown=60)