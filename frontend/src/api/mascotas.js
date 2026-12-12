// URL base del backend REST de Huellitas (Django + DRF en Docker/puerto 8000).
// Tenerla centralizada aquí facilita cambiarla luego (por ejemplo, a variables de entorno o producción).
const API_BASE_URL = "http://localhost:8000/api";

/**
 * Obtiene el listado de mascotas desde el endpoint GET /api/mascotas/.
 * Se deja desacoplada de la interfaz para que los siguientes módulos puedan
 * agregar aquí funciones como crearMascota, actualizarMascota o eliminarMascota.
 */
export async function obtenerMascotas() {
  const endpoint = `${API_BASE_URL}/mascotas/`;

  // Realiza la petición HTTP GET hacia el backend de Django
  const respuesta = await fetch(endpoint, {
    method: "GET",
    headers: {
      "Accept": "application/json",
    },
  });

  // Si el servidor responde con un código de error (4xx o 5xx), lanzamos un error descriptivo
  if (!respuesta.ok) {
    throw new Error(`Error HTTP ${respuesta.status} al consultar ${endpoint}`);
  }

  // Convierte y retorna el cuerpo JSON devuelto por Django REST Framework
  return await respuesta.json();
}