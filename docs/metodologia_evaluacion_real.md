# Metodologia de evaluacion con commits reales

# 1. Objetivo

Construir un conjunto de evaluacion basado en mensajes de commits reales, publicos y verificables, para medir el comportamiento del clasificador.

# 2. Fuentes de informacion

Los mensajes deben proceder de repositorios publicos de software.

Cada registro debe conservar el enlace directo al commit original.

No se deben presentar ejemplos inventados como commits reales.

# 3. Informacion de cada registro

Cada ejemplo debe contener:

- Identificador del registro.
- Mensaje original del commit.
- Idioma identificado o idioma desconocido.
- Categoria esperada.
- Enlace al commit original.
- Repositorio de procedencia.
- Evidencia utilizada para determinar la categoria.
- Indicacion de si contiene prefijo convencional.

# 4. Criterios para asignar la categoria esperada

1. Si existe un prefijo convencional reconocido, se registra como etiqueta declarada.
2. Si no existe prefijo, se revisan los archivos modificados y el contexto del cambio.
3. Si la evidencia no permite establecer una categoria, el registro se marca como ambiguo.
4. No se debe asignar una categoria solamente porque una palabra parezca relacionada con ella.
5. Los mensajes ambiguos no se utilizan como ejemplos de acierto o error confirmado.

# 5. Cobertura

El conjunto debe incorporar progresivamente:

- Las once categorias definidas en la taxonomia.
- Mensajes con prefijo y sin prefijo.
- Diferentes idiomas y sistemas de escritura.
- Mensajes cortos, largos y tecnicos.
- Mensajes con abreviaturas y expresiones propias de desarrolladores.

# 6. Separacion de datos

Los ejemplos se organizaran en:

- Conjunto de evaluacion.
- Conjunto de desarrollo para futuras mejoras.
- Casos ambiguos que requieren evidencia adicional.

Los ejemplos de evaluacion no deben utilizarse para ajustar las reglas antes de medir una version del motor.

# 7. Trazabilidad

Cada registro debe permitir regresar al commit original y verificar su procedencia.

Las etiquetas deben distinguir entre prefijos declarados y categorias comprobadas mediante el contexto del cambio.

# 8. Principio de integridad

No se modificara el clasificador durante la construccion de esta primera coleccion.

El objetivo es medir el motor actual y conservar una referencia confiable para comparar futuras versiones.
