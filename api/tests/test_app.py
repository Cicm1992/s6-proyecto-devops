import unittest
import sys
from pathlib import Path

# Incorporar el directorio del codigo fuente
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from app import app


class TestAPIDocumental(unittest.TestCase):

    def setUp(self):
        self.cliente = app.test_client()

    # Prueba 1: disponibilidad de la API
    def test_health(self):
        respuesta = self.cliente.get("/health")

        self.assertEqual(respuesta.status_code, 200)

        datos = respuesta.get_json()

        self.assertEqual(datos["estado"], "ok")

    # Prueba 2: consulta del catalogo
    def test_documentos(self):
        respuesta = self.cliente.get("/api/documentos")

        self.assertEqual(respuesta.status_code, 200)

        datos = respuesta.get_json()

        self.assertEqual(datos["total"], 6)
        self.assertEqual(len(datos["documentos"]), 6)

    # Prueba 3: filtro por categoria
    def test_filtro_categoria(self):
        respuesta = self.cliente.get(
            "/api/documentos?categoria=Finanzas"
        )

        self.assertEqual(respuesta.status_code, 200)

        datos = respuesta.get_json()

        self.assertEqual(datos["total"], 1)
        self.assertEqual(
            datos["documentos"][0]["categoria"],
            "Finanzas"
        )

    # Prueba 4: categoria inexistente
    def test_categoria_inexistente(self):
        respuesta = self.cliente.get(
            "/api/documentos?categoria=Inexistente"
        )

        self.assertEqual(respuesta.status_code, 200)

        datos = respuesta.get_json()

        self.assertEqual(datos["total"], 0)
        self.assertEqual(datos["documentos"], [])


if __name__ == "__main__":
    unittest.main()