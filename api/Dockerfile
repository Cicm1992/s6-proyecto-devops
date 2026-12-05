# Imagen oficial de Python como base
FROM python:3.12-slim

# Configuracion del entorno de Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Directorio de trabajo del contenedor
WORKDIR /app

# Copiar el archivo de dependencias
COPY requirements.txt .

# Instalar las dependencias de la API
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el codigo fuente de la API
COPY src/ .

# Crear un usuario sin privilegios administrativos
RUN useradd --create-home --uid 10001 appuser

# Ejecutar la aplicacion con el usuario creado
USER appuser

# Declarar el puerto interno de Flask
EXPOSE 5000

# Iniciar la aplicacion
CMD ["python", "app.py"]