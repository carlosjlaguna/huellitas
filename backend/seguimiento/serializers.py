from rest_framework import serializers

from .models import BitacoraSeguimiento


class BitacoraSeguimientoSerializer(serializers.ModelSerializer):
    """Serializa y valida los registros de seguimiento post-adopción para la API REST."""

    # Datos de referencia útiles en las respuestas de la API y Swagger
    autor_username = serializers.CharField(source="autor.username", read_only=True)
    mascota_nombre = serializers.CharField(
        source="solicitud.mascota.nombre",
        read_only=True,
    )

    class Meta:
        model = BitacoraSeguimiento
        fields = [
            "id",
            "solicitud",
            "mascota_nombre",
            "autor",
            "autor_username",
            "titulo",
            "detalle",
            "fecha_reporte",
            "creado_en",
        ]
        # El autor y las marcas de fecha se asignan automáticamente en el servidor
        read_only_fields = ["id", "autor", "fecha_reporte", "creado_en"]