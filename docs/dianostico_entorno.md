
# Diagnostico del entorno de desarrollo

**Proyecto:** Clasificador de commits con IA  
**Autor:** Jose Jamir Poloche Vargas  
**Fecha del diagnostico:** 9 de diciembre de 2026  
**Sistema de trabajo:** Windows y GitHub

# 1. Objetivo

Registrar las caracteristicas del equipo y comprobar las herramientas disponibles para preparar el entorno de desarrollo del proyecto.

Este documento sirve como evidencia de la actividad de preparacion del entorno y como referencia para tomar decisiones tecnicas.

# 2. Caracteristicas verificadas

| Elemento | Resultado |
|---|---|
| Sistema operativo | Microsoft Windows 10 |
| Version del sistema | 10.0.19045.6466 |
| Arquitectura | AMD64 (64 bits) |
| Procesadores logicos | 2 |
| Python | 3.14.10 |
| Comando python | Disponible |
| Comando py | Disponible |

# 3. Herramientas no encontradas desde CMD

| Herramienta | Resultado |
|---|---|
| Git | No reconocido como comando |
| Docker | No reconocido como comando |
| Docker Compose | No reconocido como comando |
| Bash | No reconocido como comando |
| Ollama | No reconocido como comando |
| Geany | No localizado mediante where geany |

La respuesta de `where geany` no demuestra que Geany no este instalado. Es necesario comprobar si abre desde el acceso directo o el menu de inicio.

# 4. Recursos y limitaciones del equipo

El equipo utilizado es un Acer Aspire 4253 con procesador AMD E-350 y 2 GB de RAM, segun los datos reportados anteriormente.

La memoria disponible no alcanza el minimo de 4 GB indicado para el entorno local completo de la guia.

Tambien se debe verificar desde Windows:

- Memoria RAM total reconocida.
- Espacio libre en la unidad del sistema.
- Tipo de disco: SSD o HDD.
- Estado de la virtualizacion.

Estos datos deben completarse antes de cerrar la caracterizacion del hardware.

# 5. Diferencia de versiones de Python

El equipo tiene Python 3.14.10. La guia utiliza Python 3.12 como version de referencia.

No se debe asumir compatibilidad total de todas las dependencias con Python 3.14. Las pruebas de instalacion y ejecucion deben realizarse en un entorno controlado con la version requerida por el proyecto.

# 6. Decision metodologica

Se adopta una configuracion ligera correspondiente al perfil D descrito en la guia de aprendizaje.

Las decisiones iniciales son:

1. Mantener el desarrollo y la gestion del repositorio mediante GitHub.
2. Utilizar el motor eco como alternativa local ligera.
3. Utilizar el endpoint compartido del curso para las tareas de inferencia que lo requieran, si el instructor habilita el acceso.
4. No instalar Docker Desktop, Ollama ni una maquina virtual pesada en el equipo personal mientras no se demuestre que los recursos lo permiten.
5. Preparar los scripts de instalacion y diagnostico para un entorno Linux compatible.
6. Registrar las versiones y los resultados reales de las pruebas, sin afirmar que una herramienta funciona cuando no se ha comprobado.

Esta decision no elimina las evidencias exigidas. El repositorio seguira incluyendo los archivos, pruebas, documentacion y configuraciones solicitadas por la guia.

# 7. Estado de las herramientas

| Componente | Estado |
|---|---|
| Windows | Verificado |
| Python | Verificado |
| Git | Pendiente |
| Geany | Pendiente de comprobacion grafica |
| Bash | Pendiente |
| Docker Engine | Pendiente en entorno Linux |
| Docker Compose | Pendiente en entorno Linux |
| Ollama | No previsto para el equipo personal en perfil D |
| Endpoint compartido | Pendiente de datos y autorizacion del curso |

# 8. Pendientes

- Verificar RAM, disco y virtualizacion desde el Administrador de tareas y el Explorador de archivos.
- Confirmar con el instructor el acceso al endpoint compartido.
- Crear y probar `diagnostico.sh`.
- Crear y probar `setup.sh` con protecciones para no instalar componentes pesados en equipos de recursos limitados.
- Registrar los resultados de las pruebas en este documento.

# 9. Conclusion

El equipo dispone de Python y puede utilizarse para tareas ligeras. Sin embargo, no se ha comprobado la disponibilidad de Git, Bash, Docker ni Ollama desde CMD.

La estrategia sera utilizar un entorno de trabajo acorde con los recursos disponibles y realizar las pruebas de despliegue en el entorno autorizado por el curso.

Los resultados aqui registrados corresponden al diagnostico realizado y no representan pruebas de instalacion o despliegue que todavia no se han ejecutado.
