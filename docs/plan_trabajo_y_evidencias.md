
# Plan de trabajo y evidencias del proyecto

**Autor:** Jose Jamir Poloche Vargas  
**Proyecto:** Clasificador de mensajes de commits con inteligencia artificial  
**Programa:** Implementacion de Soluciones de Inteligencia Artificial  
**Competencia:** 220501097  

---

# 1. Objetivo del documento

Organizar el desarrollo del proyecto de acuerdo con las cinco actividades de aprendizaje de la guia SENA.

Este documento permite identificar las tareas pendientes, registrar las decisiones tecnicas, conservar evidencias verificables y comprobar el cumplimiento de los requisitos de aprobacion.

El desarrollo se realizara por etapas. Cada cambio debe tener una justificacion, una prueba cuando corresponda y un registro en el historial de GitHub.

# 2. Estado inicial del proyecto

El repositorio contiene actualmente:

- Clasificador inicial de mensajes de commits.
- Categorias documentadas.
- Arquitectura inicial del proyecto.
- Metodologia de evaluacion.
- Coleccion piloto de commits reales.
- Pruebas unitarias del clasificador.
- Validaciones de integridad de los datos.
- Prueba diagnostica multilingue.
- Flujo de GitHub Actions para ejecutar las pruebas.

# Ultima verificacion registrada

- Ejecucion de GitHub Actions: run 18.
- Resultado: 19 pruebas aprobadas.
- Tiempo registrado: 0.004 segundos.
- Estado: exitoso.

Este resultado demuestra que las pruebas existentes pasaron. No demuestra por si solo que el clasificador tenga una precision alta en todos los idiomas o situaciones.

# Coleccion de commits

La coleccion piloto contiene 10 registros:

- 8 registros incluidos en la evaluacion.
- 1 registro pendiente de revision manual.
- 1 registro ambiguo excluido de las metricas.

La coleccion es una muestra inicial y no representa todavia una evaluacion amplia del comportamiento del clasificador.

# Componentes pendientes

- Script de preparacion del entorno.
- Script de diagnostico.
- Caracterizacion del modelo o motor de inferencia.
- API REST con FastAPI.
- Registro de inferencias en PostgreSQL.
- Control de privilegios de la base de datos.
- Dockerfile y Docker Compose.
- Pruebas de integracion.
- Evaluacion de carga y latencia.
- Manual tecnico e informe final.
- Copia de seguridad y restauracion.
- Version de lanzamiento v1.0.0.

# 3. Plan por actividades de aprendizaje

# AA1. Preparacion del entorno de trabajo

**Objetivo:** preparar y documentar el entorno necesario para desarrollar y ejecutar la solucion.

Tareas:

1. Revisar los requisitos tecnicos de la guia.
2. Identificar las limitaciones del equipo disponible.
3. Documentar las herramientas y versiones necesarias.
4. Crear el script `setup.sh`.
5. Crear el script `diagnostico.sh`.
6. Investigar y caracterizar el motor de inferencia que se utilizara.
7. Documentar la arquitectura inicial.

Evidencias:

- README actualizado.
- `setup.sh`.
- `diagnostico.sh`.
- Caracterizacion tecnica del motor.
- Registro de requisitos y limitaciones.
- Historial de cambios en GitHub.

**Estado:** en desarrollo.

# AA2. Desarrollo del servicio de inteligencia artificial

**Objetivo:** construir el servicio que recibe mensajes de commits, los clasifica y registra las inferencias.

Tareas:

1. Definir la arquitectura del servicio.
2. Implementar una API REST con FastAPI.
3. Crear el endpoint `/health`.
4. Crear el endpoint `/clasificar`.
5. Crear el endpoint `/inferencias`.
6. Integrar el motor de clasificacion.
7. Configurar PostgreSQL.
8. Registrar las inferencias en la base de datos.
9. Configurar un usuario de aplicacion con privilegios minimos.
10. Verificar que el usuario de aplicacion no pueda eliminar tablas.

Evidencias:

- Codigo de la API.
- Configuracion de PostgreSQL.
- Archivo `db/init.sql`.
- Pruebas de los endpoints.
- Coleccion de solicitudes para Postman.
- Diagrama de arquitectura.
- Politica de seguridad y permisos.

**Estado:** pendiente.

# AA3. Contenedorizacion e integracion continua

**Objetivo:** preparar una ejecucion reproducible y automatizar las verificaciones del proyecto.

Tareas:

1. Crear el `Dockerfile`.
2. Crear `docker-compose.yml`.
3. Configurar las variables de entorno.
4. Crear `.env.example`.
5. Configurar GitHub Actions.
6. Ejecutar pruebas automaticamente.
7. Verificar los cambios mediante ramas y pull requests.
8. Documentar el procedimiento de despliegue.

Evidencias:

- Dockerfile funcional.
- Docker Compose funcional.
- Archivo `.env.example`.
- Flujo de integracion continua.
- Ejecuciones exitosas de GitHub Actions.
- Pull request revisado y aprobado.
- Instrucciones de ejecucion reproducible.

**Estado:** pendiente.

# AA4. Evaluacion de la solucion

**Objetivo:** comprobar el funcionamiento, rendimiento y comportamiento del sistema mediante pruebas.

Tareas:

1. Elaborar un plan de pruebas.
2. Ejecutar pruebas funcionales.
3. Verificar conectividad y disponibilidad.
4. Comprobar el registro de inferencias.
5. Evaluar el comportamiento ante entradas incorrectas.
6. Medir la latencia del motor de inferencia.
7. Realizar pruebas de carga con k6.
8. Analizar los resultados y detectar cuellos de botella.
9. Proponer mejoras respaldadas por los resultados.

Evidencias:

- Plan de pruebas.
- Resultados de pruebas funcionales.
- Mediciones de latencia.
- Resultados de k6.
- Analisis de cuellos de botella.
- Registro de errores y correcciones.
- Informe de evaluacion.

**Estado:** pendiente.

# AA5. Operacion y documentacion final

**Objetivo:** entregar una solucion documentada, reproducible y preparada para su mantenimiento.

Tareas:

1. Elaborar el manual tecnico.
2. Elaborar el informe tecnico.
3. Documentar la instalacion y ejecucion.
4. Realizar una copia de seguridad.
5. Comprobar la restauracion de la copia.
6. Verificar la ejecucion desde un clon limpio.
7. Preparar la demostracion en video.
8. Corregir los detalles pendientes.
9. Publicar la version `v1.0.0`.

Evidencias:

- `docs/manual-tecnico.md`.
- `docs/informe-tecnico.md`.
- Procedimiento de copia de seguridad.
- Prueba de restauracion.
- Evidencia de ejecucion desde un clon limpio.
- Video de demostracion.
- Release `v1.0.0`.

**Estado:** pendiente.

# 4. Requisitos de aprobacion

| N.º | Requisito | Estado |
|---|---|---|
| 1 | Clonar el repositorio, configurar `.env` y ejecutar Docker Compose; `/health` debe responder. | Pendiente |
| 2 | API con `/health`, `/clasificar` y `/inferencias`; registrar inferencias en PostgreSQL. | Pendiente |
| 3 | Usuario de base de datos con privilegios minimos y sin permiso para eliminar tablas. | Pendiente |
| 4 | Integracion continua aprobada con pruebas y estilo. | Parcial |
| 5 | `setup.sh`, `diagnostico.sh`, `Dockerfile` y `docker-compose.yml` funcionales. | Pendiente |
| 6 | README, manual tecnico e informe tecnico completos. | Parcial |
| 7 | Release `v1.0.0`, historial de commits y al menos un pull request revisado. | Pendiente |

Los estados parcial y pendiente se actualizaran unicamente cuando exista evidencia verificable.

## 5. Registro de evidencias

Cada actividad debe dejar una evidencia que permita comprobar el trabajo realizado.

| Fecha | Actividad | Archivo o evidencia | Resultado | Enlace |
|---|---|---|---|---|
| Por registrar | AA1 | Repositorio y documentacion inicial | En desarrollo | Por agregar |
| Por registrar | AA1 | Scripts y caracterizacion | Pendiente | Por agregar |
| Por registrar | AA2 | API y base de datos | Pendiente | Por agregar |
| Por registrar | AA3 | Docker y GitHub Actions | Pendiente | Por agregar |
| Por registrar | AA4 | Pruebas y rendimiento | Pendiente | Por agregar |
| Por registrar | AA5 | Manual, informe y version final | Pendiente | Por agregar |

No se registraran resultados, fechas, enlaces o pruebas que no hayan sido obtenidos realmente.

# 6. Registro de decisiones tecnicas

Las decisiones importantes deben documentarse antes o durante su implementacion.

Para cada decision se registrara:

- Problema que se necesita resolver.
- Alternativas consideradas.
- Opcion seleccionada.
- Justificacion tecnica.
- Limitaciones identificadas.
- Prueba que permite verificar la decision.

| Decision | Justificacion | Evidencia |
|---|---|---|
| Mantener el clasificador inicial mientras se evalua su comportamiento. | Evitar cambios prematuros que impidan medir su linea base. | Pruebas y evaluacion inicial. |
| Separar los commits reales de los ejemplos diagnosticos. | Evitar presentar datos sinteticos como evidencia real. | Archivos de datos y metodologia. |
| Utilizar GitHub Actions para las pruebas. | Automatizar verificaciones sin depender de un equipo local potente. | Historial de ejecuciones. |
| Evaluar los requisitos del equipo antes de instalar herramientas pesadas. | Evitar configuraciones incompatibles con los recursos disponibles. | Diagnostico del entorno. |

Las decisiones podran ampliarse cuando se obtengan nuevos resultados.

# 7. Registro de problemas y soluciones

Se documentaran los problemas encontrados durante el desarrollo.

Cada registro debe contener:

1. Fecha.
2. Actividad relacionada.
3. Problema observado.
4. Causa identificada o hipotesis.
5. Solucion aplicada.
6. Prueba posterior.
7. Resultado comprobado.

| Fecha | Problema | Solucion | Verificacion |
|---|---|---|---|
| Por registrar | Pendiente de documentar | Pendiente | Pendiente |

No se inventaran errores para completar este registro. Se incluiran los problemas reales que aparezcan durante el trabajo.

# 8. Plan de demostracion en video

El video final debe mostrar el funcionamiento real del proyecto y las decisiones tomadas durante su desarrollo.

Escenas previstas:

1. Presentacion del proyecto y su objetivo.
2. Identificacion del problema que resuelve.
3. Investigacion y justificacion de las decisiones tecnicas.
4. Estructura del repositorio.
5. Arquitectura de la solucion.
6. Funcionamiento de la clasificacion.
7. Ejecucion de los endpoints.
8. Registro de inferencias en PostgreSQL.
9. Verificacion de los permisos de seguridad.
10. Ejecucion de Docker Compose.
11. GitHub Actions y pruebas.
12. Resultados de latencia y carga.
13. Copia de seguridad y restauracion.
14. Documentacion y version `v1.0.0`.

Cada escena se grabara cuando la funcionalidad correspondiente exista y haya sido verificada.

# 9. Criterios de calidad y control

- No modificar el clasificador sin una justificacion y una evaluacion previa.
- No mezclar datos reales con ejemplos sinteticos.
- Conservar las fuentes originales de los datos utilizados.
- No presentar pruebas estructurales como pruebas de precision.
- No afirmar que una funcionalidad existe si todavia no ha sido implementada.
- Ejecutar las pruebas despues de cada cambio relevante.
- Mantener commits claros y relacionados con el trabajo realizado.
- Proteger credenciales y datos sensibles.
- Registrar las limitaciones del entorno.
- Conservar evidencia verificable de los resultados.

# 10. Control de avance

Este documento se actualizara conforme se completen las actividades.

El objetivo final es entregar una solucion funcional, evaluada, documentada y reproducible, demostrando el proceso de investigacion, desarrollo, pruebas y toma de decisiones tecnicas.

**Autor:** **Jose Jamir Poloche Vargas**
