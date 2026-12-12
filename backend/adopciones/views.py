from rest_framework import permissions, viewsets

from .models import SolicitudAdopcion
from .serializers import SolicitudAdopcionSerializer


class SolicitudAdopcionViewSet(viewsets.ModelViewSet):
    """Gestiona las solicitudes de adopción filtrando según el rol del usuario autenticado."""

    serializer_class = SolicitudAdopcionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        base_qs = SolicitudAdopcion.objects.select_related("mascota", "adoptante")

        # Superusuarios y administradores ven todas las solicitudes
        if user.is_superuser or getattr(user, "rol", None) == "ADMIN":
            return base_qs.all()

        # Rescatistas ven solicitudes de las mascotas que ellos registraron
        if getattr(user, "rol", None) == "RESCATISTA":
            return base_qs.filter(mascota__rescatista=user)

        # Adoptantes solo ven sus propias solicitudes
        return base_qs.filter(adoptante=user)

    def perform_create(self, serializer):
        # Asigna automáticamente el usuario autenticado como adoptante
        serializer.save(adoptante=self.request.user)