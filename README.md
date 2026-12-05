
# SCDA - Sistema de Consulta Documental Administrativa

## 1. Descripción del proyecto

El Sistema de Consulta Documental Administrativa (SCDA) es una aplicación web desarrollada como proyecto académico de la asignatura DevOps, correspondiente a la Semana 6 de Ingeniería en Informática de IACC.

La solución permite consultar un catálogo simulado de documentos administrativos, visualizar sus categorías, versiones y estados, filtrar los documentos por categoría y comprobar la disponibilidad del servicio API.

El proyecto aplica principios de Infraestructura como Código (IaC), integración continua (CI), despliegue simulado (CD), automatización y buenas prácticas de seguridad.

## 2. Objetivos

- Implementar una arquitectura multicomponente.
- Configurar los servicios mediante Docker Compose.
- Automatizar la construcción y las pruebas.
- Implementar integración continua con GitHub Actions.
- Verificar la comunicación entre los contenedores.
- Facilitar la reproducción del entorno local.
- Aplicar buenas prácticas de seguridad y control de versiones.

## 3. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python 3.12 | Lenguaje de programación de la API. |
| Flask | Desarrollo de los endpoints de la API. |
| HTML | Estructura de la interfaz web. |
| CSS | Diseño visual de la aplicación. |
| JavaScript | Consultas y actualización de la interfaz. |
| Nginx Alpine | Servidor web y proxy inverso. |
| Docker | Construcción y ejecución de contenedores. |
| Docker Compose | Configuración declarativa de servicios. |
| Git | Control de versiones. |
| GitHub | Repositorio remoto. |
| GitHub Actions | Integración continua y despliegue simulado. |
| unittest | Pruebas automatizadas de Python. |
| Visual Studio Code | Entorno de desarrollo. |

## 4. Arquitectura de la solución

La aplicación está compuesta por dos servicios principales:

### Frontend

- Imagen: scda-frontend:1.0
- Tecnología: Nginx Alpine.
- Puerto interno: 80.
- Puerto publicado: 8080.
- Función: presentar el catálogo de documentos y actuar como proxy inverso.

### API

- Imagen: scda-api:1.0
- Tecnología: Python Flask.
- Puerto interno: 5000.
- Puerto publicado directamente: ninguno.
- Función: proporcionar los datos simulados y el estado del servicio.

Ambos componentes se comunican mediante una red Docker de tipo bridge denominada red_documental.

### Diagrama de arquitectura

```mermaid
flowchart TD
    A[Navegador web] -->|localhost:8080| B[Frontend Nginx]
    B -->|api:5000| C[API Python Flask]
    C --> D[Catalogo de documentos simulados]

    subgraph Docker Compose
        B
        C
        D
    end
```

## 5. Estructura del proyecto

```text
s6-proyecto-devops/
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml
├── api/
│   ├── src/
│   │   └── app.py
│   ├── tests/
│   │   └── test_app.py
│   ├── Dockerfile
│   └── requirements.txt
├── config/
│   └── nginx.conf
├── frontend/
│   ├── src/
│   │   ├── app.js
│   │   ├── index.html
│   │   └── styles.css
│   └── Dockerfile
├── .dockerignore
├── .env.example
├── .gitignore
├── compose.yaml
└── README.md
```

La carpeta local evidencias contiene las capturas de pantalla utilizadas en el informe académico y no es necesaria para ejecutar la aplicación.

## 6. Requisitos previos

Para ejecutar la aplicación se requiere:

- Docker Desktop en funcionamiento.
- Docker Compose habilitado.
- Git instalado.
- Navegador web.
- Visual Studio Code o un editor equivalente.
- Conexión a Internet para descargar las imágenes base y clonar el repositorio.

No es necesario instalar Python, Flask ni Nginx directamente en el computador anfitrión, debido a que estas tecnologías se ejecutan dentro de los contenedores.

## 7. Instalación del proyecto

Clonar el repositorio:

```bash
git clone https://github.com/Cicm1992/s6-proyecto-devops.git
```

Ingresar a la carpeta del proyecto:

```bash
cd s6-proyecto-devops
```

## 8. Configuración de las variables de entorno

Crear el archivo .env utilizando como referencia el archivo .env.example.

En Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

En Linux o macOS:

```bash
cp .env.example .env
```

Las principales variables de configuración son:

| Variable | Valor predeterminado | Descripción |
|---|---|---|
| APP_ENV | local | Entorno de ejecución. |
| API_PORT | 5000 | Puerto interno de la API. |
| FRONTEND_PORT | 8080 | Puerto publicado del frontend. |

El archivo .env no debe publicarse en el repositorio.

## 9. Validación de Docker Compose

Verificar la configuración declarativa:

```bash
docker compose config
```

Comprobar los servicios definidos:

```bash
docker compose config --services
```

Realizar una validación silenciosa:

```bash
docker compose config --quiet
```

Los servicios esperados son api y frontend.

## 10. Ejecución de la aplicación

Construir las imágenes e iniciar los contenedores:

```bash
docker compose up -d --build
```

Comprobar el estado de los servicios:

```bash
docker compose ps
```

Ambos contenedores deben alcanzar el estado healthy.

Abrir la aplicación desde el navegador:

http://localhost:8080

## 11. Endpoints de la API

| Endpoint | Método | Función |
|---|---|---|
| /health | GET | Comprobar el estado de la API. |
| /api/documentos | GET | Recuperar el catálogo de documentos. |
| /api/documentos?categoria=Finanzas | GET | Filtrar documentos por categoría. |

### Verificación del estado de la API

http://localhost:8080/health

Respuesta esperada:

```json
{
    "entorno": "local",
    "estado": "ok",
    "servicio": "API documental"
}
```

### Consulta del catálogo

http://localhost:8080/api/documentos

La respuesta debe contener seis documentos administrativos simulados.

### Consulta por categoría

http://localhost:8080/api/documentos?categoria=Finanzas

La respuesta debe contener un documento correspondiente a la categoría Finanzas.

## 12. Pruebas automatizadas

Las pruebas se encuentran en:

api/tests/test_app.py

Se implementaron cuatro casos de prueba mediante unittest:

| Prueba | Objetivo |
|---|---|
| test_health | Verificar la disponibilidad de la API. |
| test_documentos | Recuperar los seis documentos. |
| test_filtro_categoria | Comprobar el filtro por Finanzas. |
| test_categoria_inexistente | Verificar las consultas sin resultados. |

Construir la imagen de la API:

```bash
docker compose build api
```

Ejecutar las pruebas desde PowerShell o Bash:

```bash
docker compose run --rm --no-deps -v "${PWD}/api:/pruebas:ro" api python -m unittest discover -s /pruebas/tests -v
```

Resultado esperado:

```text
Ran 4 tests

OK
```

## 13. Comunicación interna entre contenedores

Para verificar la comunicación directa desde el frontend hacia la API, ejecutar:

```bash
docker compose exec frontend wget -qO- http://api:5000/health
```

La respuesta debe indicar un estado operativo igual a ok.

La comunicación se realiza mediante la red interna de Docker Compose, utilizando el nombre del servicio api, sin necesidad de publicar directamente el puerto 5000.

## 14. Revisión de los registros

Consultar los últimos registros de la API:

```bash
docker compose logs --tail=20 api
```

Consultar los últimos registros del frontend:

```bash
docker compose logs --tail=20 frontend
```

Los registros permiten identificar solicitudes HTTP, respuestas, comprobaciones de estado y posibles errores de ejecución.

## 15. Integración continua con GitHub Actions

El workflow se encuentra en:

.github/workflows/ci-pipeline.yml

El pipeline se activa mediante:

- Push hacia la rama main.
- Pull request hacia la rama main.
- Ejecución manual mediante workflow_dispatch.

Las etapas implementadas son:

1. Checkout del repositorio.
2. Configuración del entorno de pruebas.
3. Validación de Docker Compose.
4. Construcción de las imágenes Docker.
5. Ejecución de las pruebas unitarias.
6. Inicio del entorno de pruebas.
7. Verificación de la disponibilidad de la API.
8. Verificación del catálogo de documentos.
9. Verificación del frontend.
10. Despliegue simulado.
11. Revisión de los registros.
12. Limpieza del entorno.

El despliegue simulado no publica la aplicación en servidores externos ni plataformas Cloud.

## 16. Medidas de seguridad

El proyecto incorpora las siguientes buenas prácticas:

- Exclusión del archivo .env mediante .gitignore.
- Utilización de .env.example como plantilla de configuración.
- Exclusión de archivos innecesarios mediante .dockerignore.
- Ejecución de la API mediante un usuario sin privilegios administrativos.
- Restricción de adquisición de nuevos privilegios.
- Comunicación entre servicios mediante una red Docker propia.
- Ausencia de publicación directa del puerto de la API.
- Permisos mínimos en GitHub Actions.
- Validación automatizada antes del despliegue.
- Utilización de datos administrativos simulados.

No deben incorporarse contraseñas, tokens, credenciales ni información personal sensible al repositorio público.

Para verificar la exclusión del archivo .env:

```bash
git check-ignore .env
```

Para comprobar los archivos registrados:

```bash
git ls-files -- .env .env.example
```

El resultado debe incluir únicamente .env.example.

## 17. Detención del entorno

Para detener y eliminar los contenedores y la red interna:

```bash
docker compose down
```

Verificar que no existan contenedores asociados al proyecto:

```bash
docker compose ps -a
```

Este procedimiento conserva el código fuente y las imágenes Docker construidas.

## 18. Solución de posibles problemas

| Problema | Solución recomendada |
|---|---|
| Docker no responde. | Comprobar que Docker Desktop esté iniciado. |
| Puerto 8080 ocupado. | Liberar el puerto o ajustar FRONTEND_PORT. |
| Error en compose.yaml. | Ejecutar docker compose config y revisar la indentación. |
| Fallo durante la construcción. | Revisar los Dockerfile y las rutas de los archivos. |
| Contenedor no saludable. | Revisar los healthchecks y los registros. |
| Fallo de comunicación interna. | Comprobar la red, el nombre del servicio y el puerto. |
| Pruebas fallidas. | Revisar el código y los resultados de unittest. |

## 19. Resultados obtenidos

### Integración continua

| Indicador | Resultado |
|---|---|
| Primera ejecución del workflow | Exitosa |
| Duración total | 36 segundos |
| Etapas completadas | 12 de 12 |
| Imágenes construidas | 2 de 2 |
| Pruebas unitarias exitosas | 4 de 4 |
| Contenedores saludables | 2 de 2 |
| Despliegue simulado | Exitoso |

### Despliegue local

| Indicador | Resultado |
|---|---|
| Comprobaciones satisfactorias | 12 de 12 |
| Imágenes construidas | 2 de 2 |
| Contenedores saludables | 2 de 2 |
| Documentos recuperados | 6 de 6 |
| Categorías disponibles | 6 |
| Endpoints verificados | 2 de 2 |
| Recursos eliminados al finalizar | 3 de 3 |

Los resultados demuestran el funcionamiento de las comprobaciones realizadas y la reproducibilidad de la infraestructura en los entornos local y de integración continua.

## 20. Propuestas de mejora

- Actualizar la acción Checkout para abordar la advertencia relacionada con Node.js 20.
- Incorporar escaneo automatizado de vulnerabilidades.
- Ampliar la cobertura de las pruebas automatizadas.
- Incorporar pruebas de interfaz mediante un navegador automatizado.
- Implementar un servidor WSGI adecuado para producción.
- Incorporar almacenamiento persistente mediante una base de datos.
- Implementar mecanismos de autenticación y autorización.
- Mejorar la observabilidad mediante métricas y registros centralizados.
- Incorporar estrategias de versionado y actualización de imágenes.
- Evaluar un despliegue en ambientes de pruebas y producción.

Estas mejoras corresponden a propuestas futuras y no forman parte de la implementación actual.

## 21. Alcance y limitaciones

El proyecto corresponde a una solución académica ejecutada en un entorno local y simulado.

El catálogo utiliza datos definidos en el código fuente de la API, sin incorporar una base de datos persistente.

No se realiza un despliegue externo ni se utilizan credenciales de sistemas institucionales.

## 22. Conclusión

La implementación del Sistema de Consulta Documental Administrativa permitió aplicar principios de Infraestructura como Código, automatización, integración continua, control de versiones y administración de aplicaciones multicomponente.

La ejecución satisfactoria de las pruebas, el pipeline de GitHub Actions y el despliegue local demuestra el funcionamiento de las funcionalidades evaluadas y la reproducibilidad del entorno.

## 23. Información académica

- Institución: Instituto Profesional IACC.
- Carrera: Ingeniería en Informática.
- Asignatura: DevOps.
- Semana: 6.
- Unidad: Infraestructura como Código y configuración de servicios.
- Año: 2026.

## 24. Referencias técnicas

- Docker: https://docs.docker.com/
- Docker Compose: https://docs.docker.com/compose/
- GitHub Actions: https://docs.github.com/actions
- Git: https://git-scm.com/doc
- Python: https://docs.python.org/3/
- Flask: https://flask.palletsprojects.com/
- Nginx: https://nginx.org/en/docs/

---

Proyecto académico SCDA - DevOps - IACC 2026.
