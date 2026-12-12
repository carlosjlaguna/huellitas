// Importa la función de consulta a la API separada en la capa src/api/
import { obtenerMascotas } from "./api/mascotas.js";

// Obtiene el contenedor principal definido en frontend/index.html
const contenedorApp = document.getElementById("app");

/**
 * Renderiza la estructura base de la aplicación y el resultado
 * de la consulta al backend para verificar la comunicación 5173 <-> 8000.
 */
async function iniciarAplicacion() {
  if (!contenedorApp) {
    console.error("No se encontró el elemento #app en index.html");
    return;
  }

  // Base visual inicial mientras se consulta el backend
  contenedorApp.innerHTML = `
    <main>
      <h1>🐾 Huellitas - Interfaz Frontend (Vite.js)</h1>
      <p>Entorno del cliente configurado para la plataforma de adopción.</p>
      <section id="estado-conexion">
        <p>Verificando conexión con el backend (http://localhost:8000/api/mascotas/)...</p>
      </section>
    </main>
  `;

  const seccionEstado = document.getElementById("estado-conexion");

  try {
    // Solicita los registros reales guardados en MySQL a través de Django REST Framework
    const mascotas = await obtenerMascotas();

    // Normaliza la respuesta por si viene como arreglo directo o paginado ({ results: [...] })
    const listaMascotas = Array.isArray(mascotas) ? mascotas : (mascotas.results ?? []);

    if (listaMascotas.length === 0) {
      seccionEstado.innerHTML = `
        <p><strong>Conexión exitosa con el backend (puerto 8000).</strong> No hay mascotas registradas aún.</p>
      `;
      return;
    }

    // Construye una lista básica con las mascotas obtenidas desde la API
    const elementosLista = listaMascotas
      .map(
        (mascota) => `
          <li>
            <strong>${mascota.nombre ?? "Sin nombre"}</strong> —
            Especie: ${mascota.especie ?? "N/D"} |
            Estado: ${mascota.estado ?? "N/D"}
          </li>
        `
      )
      .join("");

    seccionEstado.innerHTML = `
      <p><strong>Conexión exitosa con el backend (puerto 8000).</strong> Mascotas encontradas: ${listaMascotas.length}</p>
      <ul>${elementosLista}</ul>
    `;
  } catch (error) {
    // Muestra un diagnóstico claro si hay fallo de red, backend apagado o bloqueo CORS del navegador
    console.error("Error al conectar con el backend:", error);
    seccionEstado.innerHTML = `
      <p><strong>No se pudo completar la lectura desde http://localhost:8000/api/mascotas/</strong></p>
      <p>Detalle técnico: ${error.message}</p>
      <p><em>Nota:</em> Si el backend está corriendo en el puerto 8000 y el navegador bloquea la petición por origen distinto (CORS), habrá que habilitar CORS en Django.</p>
    `;
  }
}

// Ejecuta la inicialización al cargar el módulo
iniciarAplicacion();