
# Diagnostico del entorno de desarrollo

**Autor:** Jose Jamir Poloche Vargas  
**Proyecto:** Clasificador de mensajes de commits con inteligencia artificial  
**Actividad:** AA1 - Preparacion del entorno de trabajo  

---

# 1. Objetivo

Identificar los recursos de hardware y software disponibles para desarrollar el proyecto, reconocer sus limitaciones y seleccionar una estrategia tecnica que permita cumplir los requisitos de la guia SENA.

El diagnostico servira como fundamento para elegir las herramientas, el motor de inferencia y la arquitectura de despliegue.

# 2. Equipo disponible

El equipo principal registrado para el desarrollo es:

| Componente | Caracteristica |
|---|---|
| Equipo | Acer Aspire 4253 |
| Procesador | AMD E-350 |
| Memoria RAM | 2 GB |
| Graficos | AMD Radeon HD 6310 |
| Almacenamiento | SSD de 224 GB |
| Sistema operativo | Windows 10 Pro |
| Version | 22H2 |
| Compilacion registrada | 19045 |

Estos datos describen el equipo de desarrollo. No se deben confundir con los recursos de una maquina de ejecucion en la nube o de GitHub Actions.

# 3. Analisis de limitaciones

Las principales limitaciones identificadas son:

- Memoria RAM inferior a 4 GB.
- Procesador de capacidad limitada para cargas modernas.
- Riesgo de lentitud al ejecutar varios servicios simultaneamente.
- Recursos insuficientes para asumir sin pruebas la ejecucion local de modelos grandes.
- Limitaciones para utilizar simultaneamente Docker, bases de datos y motores de inferencia.

Por estas razones, no se debe instalar ni ejecutar infraestructura pesada sin comprobar primero sus requisitos y su consumo o la laptop o pc puede fallar al intentar correrlo.

# 4. Estrategia de desarrollo

Se adoptara una estrategia de desarrollo por etapas:

1. Utilizar GitHub como repositorio principal.
2. Utilizar GitHub Actions para ejecutar pruebas automatizadas.
3. Mantener el clasificador ligero y separado de los servicios externos.
4. Evaluar la API y la base de datos antes de integrarlas.
5. Evitar ejecutar modelos grandes directamente en el equipo.
6. Evaluar el endpoint compartido del curso para la inferencia cuando corresponda.
7. Mantener documentadas las diferencias entre el equipo local y el entorno de despliegue.

La utilizacion de servicios compartidos se limitara a los componentes que lo requieran. No se enviaran credenciales ni datos sensibles sin autorizacion.

# 5. Herramientas previstas

| Herramienta | Uso dentro del proyecto | Estado |
|---|---|---|
| GitHub | Control de versiones y repositorio | Disponible |
| GitHub Actions | Pruebas automatizadas | Configurado |
| Python 3.12 | Desarrollo del servicio | Pendiente de verificar |
| FastAPI | API REST | Pendiente |
| PostgreSQL 16 | Persistencia de inferencias | Pendiente |
| Docker | Contenedorizacion | Pendiente |
| Ollama o endpoint autorizado | Inferencia del modelo | Pendiente de caracterizacion |
| k6 | Pruebas de carga | Pendiente |

La tabla representa las herramientas previstas, no una afirmacion de que todas esten instaladas o funcionando estan en modo experimental.

# 6. Criterios para seleccionar el motor de inferencia

Antes de seleccionar el motor se evaluaran:

- Compatibilidad con la arquitectura de la solucion.
- Requisitos de memoria y procesamiento.
- Disponibilidad del servicio.
- Latencia de respuesta.
- Limites de uso.
- Seguridad y tratamiento de los datos.
- Posibilidad de sustituir el motor sin modificar el clasificador principal.

La seleccion final debe justificarse con documentacion y pruebas funcionales.

# 7. Riesgos y medidas preventivas

| Riesgo | Medida preventiva |
|---|---|
| Consumo excesivo de RAM | Evitar servicios pesados en el equipo local. |
| Lentitud del procesador | Separar desarrollo, pruebas e inferencia. |
| Dependencia de servicios externos | Mantener una interfaz desacoplada para el motor. |
| Exposicion de credenciales | Utilizar variables de entorno y secretos protegidos. |
| Diferencias entre entornos | Documentar versiones y probar la ejecucion reproducible. |
| Fallos de conectividad | Registrar errores y definir respuestas controladas. |

# 8. Verificaciones pendientes

Las siguientes comprobaciones deben realizarse antes de declarar el entorno preparado:

- [ ] Confirmar las versiones de Python y Git.
- [ ] Verificar disponibilidad de Bash en un entorno compatible.
- [ ] Comprobar si Docker puede utilizarse en el entorno asignado.
- [ ] Identificar el endpoint compartido autorizado por el curso.
- [ ] Obtener las caracteristicas del modelo o servicio de inferencia.
- [ ] Registrar una primera medicion de latencia.
- [ ] Documentar los resultados y las limitaciones encontradas.

# 9. Conclusion tecnica

El equipo disponible presenta restricciones importantes para ejecutar simultaneamente una API, una base de datos, contenedores y un modelo de inteligencia artificial.

Por ello, se priorizara una arquitectura ligera, modular y verificable. Las pruebas automatizadas se ejecutaran en GitHub Actions y la estrategia de inferencia se definira considerando los recursos disponibles y las alternativas autorizadas por el curso.

Las decisiones definitivas se tomaran despues de comprobar las herramientas y caracteristicas del servicio de inferencia.

---

**Autor:** Jose Jamir Poloche Vargas
