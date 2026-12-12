from rest_framework.permissions import SAFE_METHODS, BasePermission


def _tiene_rol(user, *roles):
    if not user or not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    return getattr(user, "rol", None) in roles


class EsAdministrador(BasePermission):
    def has_permission(self, request, view):
        return _tiene_rol(request.user, "ADMIN")


class EsRescatistaOAdmin(BasePermission):
    def has_permission(self, request, view):
        return _tiene_rol(request.user, "RESCATISTA", "ADMIN")


class EsAdoptanteOAdmin(BasePermission):
    def has_permission(self, request, view):
        return _tiene_rol(request.user, "ADOPTANTE", "ADMIN")


class LecturaPublicaEscrituraRescatista(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return _tiene_rol(request.user, "RESCATISTA", "ADMIN")