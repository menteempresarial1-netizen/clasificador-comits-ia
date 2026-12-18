# Este archivo contiene el clasificador de mensajes de commits.
# Su trabajo es identificar el tipo de cambio sin confundir categorias.

import re  # Permite reconocer prefijos y separar palabras.
import unicodedata  # Permite comparar palabras con o sin tildes.


# Guardamos las palabras relacionadas con cada categoria.
# Se incluyen expresiones en espanol e ingles.

CATEGORIAS = {
    "feat": [
        "agrega", "agregar", "agregado", "crear", "crea",
        "nuevo", "nueva", "funcionalidad", "implementa",
        "implementar", "implementacion", "add", "added",
        "adding", "create", "created", "new", "feature",
        "introduce", "introducir"
    ],

    "fix": [
        "corrige", "corregir", "correccion", "error",
        "bug", "arregla", "arreglar", "soluciona",
        "solucionar", "fix", "fixed", "fixes",
        "resolve", "resolved", "repair", "repaired"
    ],

    "docs": [
        "documenta", "documentar", "documentacion",
        "document", "documentation", "readme", "manual",
        "guide", "guia", "changelog", "documented"
    ],

    "test": [
        "tests", "test", "testing", "prueba", "pruebas",
        "pytest", "unittest", "tested", "testing"
    ],

    "refactor": [
        "reorganiza", "reorganizar", "simplifica",
        "simplificar", "renombra", "renombrar",
        "refactor", "refactoring", "restructure",
        "reorganize", "simplify", "rename"
    ],

    "chore": [
        "actualiza", "actualizar", "dependencias",
        "dependencia", "limpieza", "configuracion",
        "mantenimiento", "update", "updated", "updating",
        "dependencies", "dependency", "maintenance",
        "configuration", "configure", "setup", "cleanup"
    ],
}


# Guardamos expresiones completas que aportan contexto.
# Ayudan a reconocer frases que una sola palabra no explica bien.

PATRONES_FRASE = {
    "docs": [
        "installation guide",
        "user guide",
        "technical guide",
        "guia de instalacion",
        "manual de usuario",
        "documentacion tecnica",
        "release notes"
    ],
    "test": [
        "automated tests",
        "unit tests",
        "integration tests",
        "regression tests",
        "test coverage"
    ]
}


# Guardamos las categorias permitidas.
# Se conserva el mismo conjunto de categorias del motor anterior.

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

    # Revisamos las expresiones completas que aportan contexto.
    # Cada frase reconocida suma dos puntos a su categoria.

    for categoria, frases in PATRONES_FRASE.items():
        for frase in frases:

            # Comparamos la frase completa dentro del mensaje.
            if frase in mensaje:
                puntuaciones[categoria] += 2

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
