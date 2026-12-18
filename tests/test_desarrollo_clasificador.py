# Pruebas de desarrollo para mejoras controladas del clasificador.
# Estos casos son independientes de la evaluacion diagnostica de 30 mensajes.

import unittest

from app.clasificador import clasificar_eco


class TestReconocimientoContextual(unittest.TestCase):

    # Una frase de pruebas debe pesar mas que la palabra add.
    def test_reconoce_pruebas_unitarias(self):
        self.assertEqual(
            clasificar_eco("add unit tests for parser"),
            "test"
        )

    # Las pruebas de integracion tambien deben reconocerse.
    def test_reconoce_pruebas_de_integracion(self):
        self.assertEqual(
            clasificar_eco("introduce integration tests for api"),
            "test"
        )

    # El prefijo explicito conserva prioridad sobre las palabras.
    def test_prefijo_explicito_tiene_prioridad(self):
        self.assertEqual(
            clasificar_eco("feat: add unit tests"),
            "feat"
        )


if __name__ == "__main__":
    unittest.main()
