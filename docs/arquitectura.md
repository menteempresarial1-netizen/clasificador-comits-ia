# ARQUITECTURA TECNICA

## 1. PROPOSITO

Definir la organizacion tecnica del clasificador inteligente de commits y sus componentes.

## 2. COMPONENTES PREVISTOS

- **Núcleo:** validacion y procesamiento inicial de los datos.
- **Clasificador:** asignacion de categorias a los cambios de software.
- **Motor de inferencia:** integracion con un modelo de inteligencia artificial mediante un endpoint autorizado.
- **API:** recepcion de solicitudes y entrega de resultados.
- **Base de datos:** almacenamiento de resultados y registros mediante PostgreSQL.
- **Pruebas:** verificacion automatizada del funcionamiento.

## 3. Estrategia de recursos

El desarrollo se realizara con un equipo de hardware limitado. Se priorizara el procesamiento ligero y se delegaran las operaciones de inferencia que requieran mas recursos a un servicio externo autorizado.

## 4. SEGURIDAD

- No almacenar contraseñas ni claves API en el repositorio.
- Validar los datos recibidos.
- Limitar los permisos de acceso.
- Registrar los resultados sin exponer informacion sensible.

## 5. ESTADO

Documento inicial de diseño. La arquitectura se actualizara a medida que los componentes sean implementados y probados.
