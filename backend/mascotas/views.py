from rest_framework import viewsets

from usuarios.permissions import LecturaPublicaEscrituraRescatista

from .models import Mascota
from .serializers import MascotaSerializer


class MascotaViewSet(viewsets.ModelViewSet):
    """Provee operaciones CRUD para mascotas con lectura pública y escritura por rescatista/admin."""

    queryset = Mascota.objects.select_related("rescatista").all()
    serializer_class = MascotaSerializer
    permission_classes = [LecturaPublicaEscrituraRescatista]

    def perform_create(self, serializer):
        # Vincula automáticamente la mascota creada con el usuario autenticado actual
        serializer.save(rescatista=self.request.user)