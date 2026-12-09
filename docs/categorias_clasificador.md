
# Categorias del clasificador de commits

# 1. Objetivo

Definir las categorias que utilizara el clasificador
para identificar la intencion de los mensajes de commits.

La clasificacion debe ser independiente del idioma
utilizado por la persona.

# 2. Categorias principales

| Categoria | Descripcion |
|---|---|
| feat | Incorpora nuevas funcionalidades. |
| fix | Corrige errores o comportamientos incorrectos. |
| docs | Crea o modifica documentacion. |
| test | Incorpora o modifica pruebas. |
| refactor | Reorganiza el codigo sin cambiar su comportamiento externo. |
| chore | Realiza tareas generales de mantenimiento. |

# 3. Categorias adicionales

| Categoria | Descripcion |
|---|---|
| build | Modifica procesos de compilacion o construccion. |
| ci | Modifica integracion y automatizacion continua. |
| perf | Mejora el rendimiento del sistema. |
| style | Modifica formato o estilo sin alterar el comportamiento. |
| revert | Revierte cambios registrados anteriormente. |

## 4. Categoria de reserva

| Categoria | Descripcion |
|---|---|
| otros | Mensajes que no pueden clasificarse con evidencia suficiente. |

# 5. Reglas de clasificacion

1. Un prefijo convencional reconocido tiene prioridad.
2. Sin prefijo, se analiza el significado del mensaje.
3. La clasificacion debe admitir diferentes idiomas.
4. Si existe ambiguedad, no se debe inventar una categoria.
5. Los resultados desconocidos deben conservarse como otros.
6. Una categoria nueva debe incorporarse mediante evaluacion y pruebas.

# 6. Principios de evolucion

- Mantener un motor determinista como base.
- Medir el rendimiento antes de modificar las reglas.
- Evitar aprendizaje basado en predicciones no verificadas.
- Evaluar cada mejora con pruebas anteriores y nuevas.
- Conservar mecanismos de versionado y recuperacion.

# 7. Estado actual

Las once categorias convencionales estan definidas
como objetivo de evolucion del proyecto.

El clasificador actual todavia no implementa todas ellas
ni ofrece cobertura multilingue completa.
