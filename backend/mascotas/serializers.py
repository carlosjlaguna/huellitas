from rest_framework import serializers

from .models import Mascota


class MascotaSerializer(serializers.ModelSerializer):
    """Serializa y valida los datos del modelo Mascota para la API REST."""

    # Expone el nombre de usuario del rescatista sin requerir enviarlo manualmente
    rescatista_username = serializers.CharField(
        source="rescatista.username",
        read_only=True,
    )

    class Meta:
        model = Mascota
        fields = [
            "id",
            "nombre",
            "especie",
            "raza",
            "edad_meses",
            "descripcion",
            "estado",
            "rescatista",
            "rescatista_username",
            "creado_en",
        ]
        # El rescatista se asigna desde el usuario autenticado en la vista
        read_only_fields = ["id", "rescatista", "creado_en"]