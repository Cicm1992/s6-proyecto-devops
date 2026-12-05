const tabla = document.getElementById("tabla-documentos");
const selector = document.getElementById("categoria");
const estadoAPI = document.getElementById("estado-api");
const totalDocumentos = document.getElementById("total-documentos");
const totalCategorias = document.getElementById("total-categorias");
const mensaje = document.getElementById("mensaje");

// Comprobar el estado operativo de la API
async function verificarAPI() {
    try {
        const respuesta = await fetch("/health");

        if (!respuesta.ok) {
            throw new Error("API no disponible");
        }

        const datos = await respuesta.json();

        if (datos.estado !== "ok") {
            throw new Error("Estado incorrecto");
        }

        estadoAPI.textContent = "Operativa";
        estadoAPI.className = "operativo";

    } catch (error) {
        estadoAPI.textContent = "No disponible";
        estadoAPI.className = "no-operativo";
        console.error(error);
    }
}

// Consultar los documentos desde la API
async function cargarDocumentos() {
    try {
        const categoriaSeleccionada = selector.value;

        const respuesta = await fetch("/api/documentos");

        if (!respuesta.ok) {
            throw new Error("Error al consultar documentos");
        }

        const datos = await respuesta.json();
        const documentos = datos.documentos;

        totalDocumentos.textContent = documentos.length;

        const categorias = [
            ...new Set(documentos.map(doc => doc.categoria))
        ].sort();

        totalCategorias.textContent = categorias.length;

        selector.replaceChildren(
            new Option("Todas las categorías", "")
        );

        categorias.forEach(categoria => {
            selector.add(new Option(categoria, categoria));
        });

        selector.value = categoriaSeleccionada;

        await mostrarDocumentos();

    } catch (error) {
        tabla.replaceChildren();
        totalDocumentos.textContent = "0";
        totalCategorias.textContent = "0";
        mensaje.textContent =
            "No fue posible cargar los documentos desde la API.";

        console.error(error);
    }
}

// Mostrar documentos y aplicar filtro por categoría
async function mostrarDocumentos() {
    try {
        const categoria = selector.value;

        const url = categoria
            ? `/api/documentos?categoria=${encodeURIComponent(categoria)}`
            : "/api/documentos";

        const respuesta = await fetch(url);

        if (!respuesta.ok) {
            throw new Error("Error al obtener los documentos");
        }

        const datos = await respuesta.json();

        tabla.replaceChildren();

        datos.documentos.forEach(documento => {
            const fila = document.createElement("tr");

            const valores = [
                documento.id,
                documento.nombre,
                documento.categoria,
                documento.version,
                documento.estado
            ];

            valores.forEach((valor, indice) => {
                const celda = document.createElement("td");
                celda.textContent = valor;

                if (indice === 4) {
                    celda.className = valor === "Vigente"
                        ? "vigente"
                        : "revision";
                }

                fila.appendChild(celda);
            });

            tabla.appendChild(fila);
        });

        mensaje.textContent =
            `Documentos encontrados: ${datos.total}`;

    } catch (error) {
        tabla.replaceChildren();
        mensaje.textContent =
            "Error de comunicación con la API.";

        console.error(error);
    }
}

// Actualizar los datos manualmente
document.getElementById("actualizar")
    .addEventListener("click", () => {
        verificarAPI();
        cargarDocumentos();
    });

// Aplicar filtro al seleccionar una categoría
selector.addEventListener("change", mostrarDocumentos);

// Inicializar la aplicación
verificarAPI();
cargarDocumentos();