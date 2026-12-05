import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Catálogo simulado de documentos administrativos
documentos = [
    {
        "id": "001",
        "nombre": "Reglamento interno",
        "categoria": "Normativa",
        "version": "1.0",
        "estado": "Vigente"
    },
    {
        "id": "002",
        "nombre": "Manual de procedimientos",
        "categoria": "Operaciones",
        "version": "2.0",
        "estado": "Vigente"
    },
    {
        "id": "003",
        "nombre": "Formulario de vacaciones",
        "categoria": "Recursos Humanos",
        "version": "1.2",
        "estado": "Vigente"
    },
    {
        "id": "004",
        "nombre": "Informe presupuestario",
        "categoria": "Finanzas",
        "version": "1.0",
        "estado": "Vigente"
    },
    {
        "id": "005",
        "nombre": "Protocolo de seguridad",
        "categoria": "Prevención de riesgos",
        "version": "2.1",
        "estado": "Vigente"
    },
    {
        "id": "006",
        "nombre": "Procedimiento de adquisiciones",
        "categoria": "Administración",
        "version": "1.3",
        "estado": "En revisión"
    }
]


# Endpoint para verificar el estado de la API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "estado": "ok",
        "servicio": "API documental",
        "entorno": os.getenv("APP_ENV", "local")
    }), 200


# Endpoint para consultar los documentos
@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    categoria = request.args.get("categoria")

    if categoria:
        resultado = [
            documento for documento in documentos
            if documento["categoria"].lower() == categoria.lower()
        ]
    else:
        resultado = documentos

    return jsonify({
        "total": len(resultado),
        "documentos": resultado
    }), 200


# Inicio del servidor Flask
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("API_PORT", "5000")),
        debug=False
    )