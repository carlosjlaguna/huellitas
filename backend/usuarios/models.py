from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    class Rol(models.TextChoices):
        ADMIN = "ADMIN", "Administrador"
        RESCATISTA = "RESCATISTA", "Rescatista / Refugio"
        ADOPTANTE = "ADOPTANTE", "Adoptante"

    rol = models.CharField(
        max_length=20,
        choices=Rol.choices,
        default=Rol.ADOPTANTE,
    )
    telefono = models.CharField(max_length=25, blank=True)

    def __str__(self):
        return f"{self.username} ({self.get_rol_display()})"