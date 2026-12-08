
# Importamos unittest para realizar pruebas automaticas.
import unittest

# Importamos la funcion que vamos a probar.
from app.clasificador import clasificar_eco


# Creamos la clase que contiene las pruebas.
class PruebasClasificador(unittest.TestCase):

    # Probamos si reconoce una nueva funcionalidad.
    def test_clasifica_nueva_funcionalidad(self):
        resultado = clasificar_eco("feat: agregar inicio de sesion")
        self.assertEqual(resultado, "feat")

    # Probamos si reconoce la correccion de un error.
    def test_clasifica_correccion(self):
        resultado = clasificar_eco("fix: corregir error al iniciar")
        self.assertEqual(resultado, "fix")

    # Probamos si reconoce cambios en la documentacion.
    def test_clasifica_documentacion(self):
        resultado = clasificar_eco("docs: actualizar el readme")
        self.assertEqual(resultado, "docs")

    # Probamos si reconoce las pruebas del proyecto.
    def test_clasifica_pruebas(self):
        resultado = clasificar_eco("test: agregar pruebas automaticas")
        self.assertEqual(resultado, "test")

    # Probamos si reconoce cambios de organizacion del codigo.
    def test_clasifica_refactorizacion(self):
        resultado = clasificar_eco("refactor: simplificar funciones")
        self.assertEqual(resultado, "refactor")

    # Probamos si reconoce tareas de mantenimiento.
    def test_clasifica_mantenimiento(self):
        resultado = clasificar_eco("chore: actualizar dependencias")
        self.assertEqual(resultado, "chore")

    # Probamos que devuelva otros cuando no reconoce el mensaje.
    def test_clasifica_mensaje_desconocido(self):
        resultado = clasificar_eco("cambio sin categoria")
        self.assertEqual(resultado, "otros")

    # Comprobamos que no acepte datos que no sean texto.
    def test_rechaza_datos_que_no_son_texto(self):
        with self.assertRaises(TypeError):
            clasificar_eco(123)

    # Comprobamos que no acepte mensajes vacios.
    def test_rechaza_mensaje_vacio(self):
        with self.assertRaises(ValueError):
            clasificar_eco("   ")

    # Comprobamos que no acepte mensajes muy largos.
    def test_rechaza_mensaje_demasiado_largo(self):
        mensaje = "a" * 501

        with self.assertRaises(ValueError):
            clasificar_eco(mensaje)


# Ejecutamos las pruebas cuando abrimos este archivo directamente.
if __name__ == "__main__":
    unittest.main()
