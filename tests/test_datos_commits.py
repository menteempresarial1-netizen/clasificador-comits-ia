
# Importamos json para leer la coleccion de commits reales.
import json

# Importamos unittest para crear y ejecutar las pruebas.
import unittest

# Importamos Path para localizar el archivo de datos.
from pathlib import Path

# Definimos la ruta principal del proyecto.
BASE_DIR = Path(__file__).resolve().parent.parent

# Definimos la ubicacion del archivo JSON que vamos a revisar.
ARCHIVO_DATOS = BASE_DIR / "datos" / "commits_reales.json"

# Definimos las categorias permitidas en la coleccion.
CATEGORIAS_VALIDAS = {
    "feat", "fix", "docs", "test", "refactor", "chore",
    "build", "ci", "perf", "style", "revert", "otros"
}

# Definimos los campos que debe tener cada registro.
CAMPOS_OBLIGATORIOS = {
    "id",
    "mensaje",
    "idioma",
    "repositorio",
    "url_commit",
    "sha",
    "tiene_prefijo",
    "estado_fuente",
    "estado_etiqueta",
    "incluido_en_metricas",
    "conjunto"
}


# Creamos una clase para agrupar las pruebas de la coleccion.
class TestDatosCommits(unittest.TestCase):

    # Cargamos el archivo JSON antes de ejecutar las pruebas.
    @classmethod
    def setUpClass(cls):
        with ARCHIVO_DATOS.open("r", encoding="utf-8") as archivo:
            cls.datos = json.load(archivo)

        # Guardamos los registros para reutilizarlos en las pruebas.
        cls.registros = cls.datos["registros"]

    # Comprobamos que el archivo tenga una lista de registros.
    def test_existe_lista_de_registros(self):
        self.assertIn("registros", self.datos)
        self.assertIsInstance(self.registros, list)
        self.assertGreater(len(self.registros), 0)

    # Comprobamos que no existan identificadores repetidos.
    def test_no_hay_identificadores_duplicados(self):
        identificadores = [registro["id"] for registro in self.registros]
        self.assertEqual(len(identificadores), len(set(identificadores)))

    # Comprobamos que todos los registros tengan sus campos necesarios.
    def test_campos_obligatorios(self):
        for registro in self.registros:
            with self.subTest(registro=registro.get("id")):
                faltantes = CAMPOS_OBLIGATORIOS - registro.keys()
                self.assertEqual(faltantes, set())

    # Comprobamos que los mensajes y datos principales no esten vacios.
    def test_campos_principales_no_vacios(self):
        for registro in self.registros:
            with self.subTest(registro=registro.get("id")):
                self.assertTrue(registro["mensaje"].strip())
                self.assertTrue(registro["repositorio"].strip())
                self.assertTrue(registro["sha"].strip())

    # Comprobamos que cada enlace corresponda al repositorio y al SHA.
    def test_enlaces_y_sha(self):
        for registro in self.registros:
            with self.subTest(registro=registro.get("id")):
                repositorio = registro["repositorio"]
                sha = registro["sha"]
                url = registro["url_commit"]

                self.assertEqual(len(sha), 40)
                self.assertTrue(
                    all(caracter in "0123456789abcdef" for caracter in sha.lower())
                )
                self.assertEqual(
                    url,
                    f"https://github.com/{repositorio}/commit/{sha}"
                )

    # Comprobamos que las categorias registradas sean reconocidas.
    def test_categorias_validas(self):
        for registro in self.registros:
            with self.subTest(registro=registro.get("id")):
                esperada = registro["categoria_esperada"]
                candidata = registro.get("categoria_candidata")

                if esperada is not None:
                    self.assertIn(esperada, CATEGORIAS_VALIDAS)

                if candidata is not None:
                    self.assertIn(candidata, CATEGORIAS_VALIDAS)

    # Comprobamos que los registros ambiguos no entren en las metricas.
    def test_ambiguos_excluidos_de_metricas(self):
        for registro in self.registros:
            with self.subTest(registro=registro.get("id")):
                if registro["estado_etiqueta"] == "ambigua":
                    self.assertFalse(registro["incluido_en_metricas"])
                    self.assertEqual(registro["conjunto"], "ambiguos")

    # Comprobamos que los registros de revision manual esten separados.
    def test_revision_manual_separada(self):
        for registro in self.registros:
            with self.subTest(registro=registro.get("id")):
                if registro["estado_etiqueta"] == "revision_manual":
                    self.assertFalse(registro["incluido_en_metricas"])
                    self.assertEqual(registro["conjunto"], "revision_manual")


# Permitimos ejecutar las pruebas directamente desde Python.
if __name__ == "__main__":
    unittest.main()
