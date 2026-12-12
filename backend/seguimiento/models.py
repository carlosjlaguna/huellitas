from django.conf import settings
from django.db import models

from adopciones.models import SolicitudAdopcion


class BitacoraSeguimiento(models.Model):
    """Registra controles, visitas o novedades post-adopción vinculados a una solicitud."""

    # Solicitud de adopción asociada al seguimiento post-adopción
    solicitud = models.ForeignKey(
        SolicitudAdopcion,
        on_delete=models.CASCADE,
        related_name="bitacoras",
    )
    # Usuario que registra la entrada de seguimiento (rescatista, admin o adoptante)
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bitacoras_registradas",
    )
    # Resumen corto del control o novedad
    titulo = models.CharField(max_length=150)
    # Detalle del estado de salud, adaptación o convivencia de la mascota
    detalle = models.TextField()
    # Fecha del control o reporte post-adopción
    fecha_reporte = models.DateField(auto_now_add=True)
    # Fecha y hora automática de creación del registro
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]

    def __str__(self):
        return f"Seguimiento #{self.id} - {self.titulo}"