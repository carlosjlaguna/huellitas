from django.conf import settings
from django.db import models

from mascotas.models import Mascota


class SolicitudAdopcion(models.Model):
    """Registra una solicitud de adopción enviada por un adoptante sobre una mascota."""

    class EstadoSolicitud(models.TextChoices):
        PENDIENTE = "PENDIENTE", "Pendiente"
        APROBADA = "APROBADA", "Aprobada"
        RECHAZADA = "RECHAZADA", "Rechazada"

    # Mascota sobre la cual se solicita la adopción
    mascota = models.ForeignKey(
        Mascota,
        on_delete=models.CASCADE,
        related_name="solicitudes",
    )
    # Usuario adoptante que realiza la solicitud
    adoptante = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="solicitudes_adopcion",
    )
    # Motivo o información del hogar proporcionada por el adoptante
    motivo = models.TextField()
    # Estado actual de revisión de la solicitud
    estado = models.CharField(
        max_length=20,
        choices=EstadoSolicitud.choices,
        default=EstadoSolicitud.PENDIENTE,
    )
    # Notas internas de evaluación del rescatista o administrador
    observaciones = models.TextField(blank=True)
    # Fecha y hora de registro de la solicitud
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]
        # Evita múltiples solicitudes duplicadas del mismo adoptante a la misma mascota
        constraints = [
            models.UniqueConstraint(
                fields=["mascota", "adoptante"],
                name="unique_solicitud_mascota_adoptante",
            )
        ]

    def __str__(self):
        return f"Solicitud #{self.id} - {self.mascota.nombre} ({self.get_estado_display()})"