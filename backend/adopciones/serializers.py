from rest_framework import serializers

from .models import SolicitudAdopcion


class SolicitudAdopcionSerializer(serializers.ModelSerializer):
    """Serializa y valida las solicitudes de adopción para la API REST."""

    # Datos legibles para facilitar el consumo desde el frontend o Swagger
    mascota_nombre = serializers.CharField(source="mascota.nombre", read_only=True)
    adoptante_username = serializers.CharField(
        source="adoptante.username",
        read_only=True,
    )

    class Meta:
        model = SolicitudAdopcion
        fields = [
            "id",
            "mascota",
            "mascota_nombre",
            "adoptante",
            "adoptante_username",
            "motivo",
            "estado",
            "observaciones",
            "creado_en",
        ]
        # El adoptante se asigna desde el usuario autenticado que envía la solicitud
        read_only_fields = ["id", "adoptante", "creado_en"]

    def validate_mascota(self, mascota):
        # Impide postular a una mascota que ya fue adoptada
        if mascota.estado == "ADOPTADO":
            raise serializers.ValidationError(
                "No se puede solicitar adopción para una mascota ya adoptada."
            )
        return mascota