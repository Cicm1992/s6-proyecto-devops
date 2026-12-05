# Imagen oficial de Nginx basada en Alpine
FROM nginx:alpine

# Copiar los archivos de la interfaz web
COPY frontend/src/ /usr/share/nginx/html/

# Copiar la configuracion del proxy inverso
COPY config/nginx.conf /etc/nginx/conf.d/default.conf

# Declarar el puerto interno del frontend
EXPOSE 80

# Iniciar Nginx en primer plano
CMD ["nginx", "-g", "daemon off;"]