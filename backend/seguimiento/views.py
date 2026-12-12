from rest_framework import permissions, viewsets

from .models import BitacoraSeguimiento
from .serializers import BitacoraSeguimientoSerializer


class BitacoraSeguimientoViewSet(viewsets.ModelViewSet):
    """Gestiona las bitácoras de seguimiento filtrando por el rol del usuario autenticado."""

    serializer_class = BitacoraSeguimientoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        base_qs = BitacoraSeguimiento.objects.select_related(
            "solicitud",
            "solicitud__mascota",
            "solicitud__adoptante",
            "autor",
        )

        # Superusuarios y administradores ven todas las bitácoras
        if user.is_superuser or getattr(user, "rol", None) == "ADMIN":
            return base_qs.all()

        # Rescatistas ven bitácoras de solicitudes de mascotas que registraron
        if getattr(user, "rol", None) == "RESCATISTA":
            return base_qs.filter(solicitud__mascota__rescatista=user)

        # Adoptantes ven bitácoras de sus propias solicitudes de adopción
        return base_qs.filter(solicitud__adoptante=user)

    def perform_create(self, serializer):
        # Asigna automáticamente al usuario autenticado como autor de la bitácora
        serializer.save(autor=self.request.user)