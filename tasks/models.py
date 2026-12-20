from django.db import models


class Task(models.Model):
    """
    Modelo que representa una tarea del sistema de gestión.
    Cumple con los requisitos del reto técnico de Yuhu.
    """
    title = models.CharField(
        max_length=200,
        verbose_name="Título",
        help_text="Título breve de la tarea"
    )
    email = models.EmailField(
        verbose_name="Correo electrónico",
        help_text="Email al que se enviarán las notificaciones"
    )
    description = models.TextField(
        verbose_name="Descripción",
        help_text="Detalle completo de la tarea"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de creación"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Última actualización"
    )

    class Meta:
        verbose_name = "Tarea"
        verbose_name_plural = "Tareas"
        ordering = ['-created_at']

    def __str__(self):
        return self.title