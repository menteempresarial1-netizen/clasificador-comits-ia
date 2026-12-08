
# Este archivo contiene el primer clasificador de commits.
# Su trabajo es identificar qué tipo de cambio describe un mensaje.

import re  # Importamos re para separar las palabras del mensaje.


# Guardamos las palabras que identifican cada tipo de cambio.
# Cada categoría tiene varias palabras relacionadas.

CATEGORIAS = {
    "feat": ["feat", "agrega", "agregar", "nuevo", "nueva", "implementa"],
    "fix": ["fix", "corrige", "corregir", "error", "bug", "arregla"],
    "docs": ["docs", "documenta", "documentar", "readme", "manual"],
    "test": ["test", "tests", "prueba", "pruebas", "pytest"],
    "refactor": ["refactor", "reorganiza", "simplifica", "renombra"],
    "chore": ["chore", "actualiza", "dependencias", "limpieza", "configuracion"],
}


# Creamos una función que recibe el mensaje de un commit.
def clasificar_eco(mensaje):

    # Comprobamos que el dato recibido sea texto.
    if not isinstance(mensaje, str):
        raise TypeError("El mensaje debe ser texto.")

    # Quitamos espacios innecesarios y convertimos a minúsculas.
    mensaje = mensaje.strip().lower()

    # No permitimos mensajes vacíos.
    if not mensaje:
        raise ValueError("El mensaje no puede estar vacío.")

    # Limitamos el mensaje para evitar entradas demasiado largas.
    if len(mensaje) > 500:
        raise ValueError("El mensaje supera los 500 caracteres.")

    # Separamos el mensaje en palabras y eliminamos signos.
    palabras = re.findall(r"[a-záéíóúñ]+", mensaje)

    # Revisamos cada categoría y sus palabras relacionadas.
    for categoria, palabras_clave in CATEGORIAS.items():

        # Comprobamos si alguna palabra del mensaje coincide.
        for palabra in palabras_clave:

            # Si encontramos una coincidencia, devolvemos la categoría.
            if palabra in palabras:
                return categoria

    # Si no encontramos coincidencias, no inventamos una clasificación.
    return "otros"
