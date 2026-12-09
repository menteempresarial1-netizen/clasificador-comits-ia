
# Este archivo contiene el clasificador de mensajes de commits.
# Su trabajo es identificar el tipo de cambio sin confundir categorias.

import re  # Permite reconocer prefijos y separar palabras.
import unicodedata  # Permite comparar palabras con o sin tildes.


# Guardamos las palabras relacionadas con cada categoria.
# Estas palabras se utilizan cuando no existe un prefijo explicito.

CATEGORIAS = {
    "feat": ["agrega", "agregar", "nuevo", "nueva", "implementa", "implementar", "funcionalidad"],
    "fix": ["corrige", "corregir", "error", "bug", "arregla", "arreglar", "soluciona"],
    "docs": ["documenta", "documentar", "documentacion", "readme", "manual"],
    "test": ["tests", "prueba", "pruebas", "pytest", "unittest"],
    "refactor": ["reorganiza", "reorganizar", "simplifica", "simplificar", "renombra", "renombrar"],
    "chore": ["actualiza", "actualizar", "dependencias", "limpieza", "configuracion", "mantenimiento"],
}


# Guardamos las categorias permitidas.
# El orden permite mantener una lista unica de categorias reconocidas.

CATEGORIAS_VALIDAS = tuple(CATEGORIAS.keys())


# Creamos una funcion para normalizar el texto.
# Asi podemos comparar palabras con o sin tildes.

def normalizar_texto(texto):

    # Convertimos el texto a minusculas.
    texto = texto.lower()

    # Separamos las letras de sus marcas de acento.
    texto = unicodedata.normalize("NFD", texto)

    # Eliminamos las marcas de acento.
    texto = "".join(
        caracter for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )

    # Devolvemos el texto preparado para comparar.
    return texto


# Creamos la funcion principal del clasificador.
def clasificar_eco(mensaje):

    # Comprobamos que el dato recibido sea texto.
    if not isinstance(mensaje, str):
        raise TypeError("El mensaje debe ser texto.")

    # Quitamos espacios innecesarios.
    mensaje = mensaje.strip()

    # No permitimos mensajes vacios.
    if not mensaje:
        raise ValueError("El mensaje no puede estar vacio.")

    # Limitamos la longitud del mensaje.
    if len(mensaje) > 500:
        raise ValueError("El mensaje supera los 500 caracteres.")

    # Normalizamos el texto para facilitar su analisis.
    mensaje = normalizar_texto(mensaje)

    # Buscamos una categoria escrita directamente al comienzo.
    # Tambien aceptamos formatos como feat(api): o fix(login):.

    prefijo = re.match(
        r"^(feat|fix|docs|test|refactor|chore)(?:\([a-z0-9._/-]+\))?!?:",
        mensaje
    )

    # Si existe un prefijo valido, tiene prioridad absoluta.
    if prefijo:
        return prefijo.group(1)

    # Separamos el mensaje en palabras.
    palabras = re.findall(r"[a-z0-9]+", mensaje)

    # Guardamos la puntuacion de cada categoria.
    puntuaciones = {}

    # Revisamos las palabras clave de cada categoria.
    for categoria, palabras_clave in CATEGORIAS.items():

        # Contamos las coincidencias encontradas.
        coincidencias = sum(
            1 for palabra in palabras_clave
            if palabra in palabras
        )

        # Guardamos el resultado de esa categoria.
        puntuaciones[categoria] = coincidencias

    # Buscamos la puntuacion mas alta.
    puntuacion_maxima = max(puntuaciones.values())

    # Si no encontramos coincidencias, devolvemos otros.
    if puntuacion_maxima == 0:
        return "otros"

    # Guardamos las categorias que tienen la puntuacion mas alta.
    mejores_categorias = [
        categoria
        for categoria, puntuacion in puntuaciones.items()
        if puntuacion == puntuacion_maxima
    ]

    # Si hay empate, no inventamos una clasificacion.
    if len(mejores_categorias) != 1:
        return "otros"

    # Devolvemos la unica categoria con mayor puntuacion.
    return mejores_categorias[0]
