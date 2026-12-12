from django.conf import settings
from django.db import models


class Mascota(models.Model):
    """Representa una mascota disponible o en proceso de adopción dentro de Huellitas."""

    class Especie(models.TextChoices):
        PERRO = "PERRO", "Perro"
        GATO = "GATO", "Gato"
        OTRO = "OTRO", "Otro"

    class Estado(models.TextChoices):
        DISPONIBLE = "DISPONIBLE", "Disponible"
        EN_PROCESO = "EN_PROCESO", "En proceso"
        ADOPTADO = "ADOPTADO", "Adoptado"

    # Nombre visible de la mascota en el catálogo
    nombre = models.CharField(max_length=120)
    # Clasificación principal de la especie
    especie = models.CharField(
        max_length=20,
        choices=Especie.choices,
        default=Especie.PERRO,
    )
    # Raza opcional o "Mestizo"
    raza = models.CharField(max_length=120, blank=True)
    # Edad aproximada expresada en meses
    edad_meses = models.PositiveIntegerField(default=1)
    # Descripción general de salud, temperamento y cuidados
    descripcion = models.TextField(blank=True)
    # Estado actual dentro del flujo de adopción
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.DISPONIBLE,
    )
    # Usuario rescatista o administrador que registró la mascota
    rescatista = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="mascotas_registradas",
    )
    # Fecha y hora automática de creación del registro
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]

    def __str__(self):
        return f"{self.nombre} ({self.get_especie_display()}) - {self.get_estado_display()}"
