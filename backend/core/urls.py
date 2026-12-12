from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from rest_framework.routers import DefaultRouter

from adopciones.views import SolicitudAdopcionViewSet
from mascotas.views import MascotaViewSet
from seguimiento.views import BitacoraSeguimientoViewSet
from usuarios.views import UsuarioViewSet

# Router principal para registrar todos los endpoints CRUD de la API REST
router = DefaultRouter()
router.register(r"usuarios", UsuarioViewSet, basename="usuario")
router.register(r"mascotas", MascotaViewSet, basename="mascota")
router.register(r"solicitudes", SolicitudAdopcionViewSet, basename="solicitud")
router.register(r"seguimiento", BitacoraSeguimientoViewSet, basename="seguimiento")

urlpatterns = [
    # Panel de administración de Django
    path("admin/", admin.site.urls),
    # Rutas generadas automáticamente por DRF bajo /api/
    path("api/", include(router.urls)),
    # Esquema OpenAPI (JSON/YAML) y documentaciones interactivas
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
    # Rutas de vistas HTML existentes en la app usuarios
    path("", include("usuarios.urls")),
]