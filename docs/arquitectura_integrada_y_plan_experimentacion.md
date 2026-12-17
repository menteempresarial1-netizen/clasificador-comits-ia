Arquitectura integrada y plan de experimentación

Autor: Jose Jamir Poloche Vargas
Proyecto: Clasificador de mensajes de commits con inteligencia artificial
Programa: Implementación de Soluciones de Inteligencia Artificial
Competencia: 220501097
Versión: 0.1
Estado: Diseño propuesto

1. Propósito

Definir una arquitectura integrada para el clasificador de mensajes de commits, en la cual el núcleo principal pueda utilizar diferentes capacidades auxiliares para mejorar
el análisis, la clasificación, la verificación y la calidad de sus resultados.

La solución se desarrollará como un único sistema. Sus capacidades auxiliares no serán aplicaciones independientes, sino componentes especializados que colaborarán con el núcleo
cuando una solicitud lo requiera.

La arquitectura se apoyará en experimentación controlada. Las capacidades que se incorporen deberán demostrar su utilidad mediante pruebas, resultados comparables
y evidencias verificables.

2. Objetivo general

Diseñar y desarrollar un sistema inteligente de clasificación de commits que combine procesamiento determinista, análisis semántico, investigación documental,
memoria de conocimiento y mecanismos de validación, utilizando los recursos disponibles de manera eficiente.

3. Principio arquitectónico: un núcleo y múltiples capacidades auxiliares

La arquitectura se organiza mediante un núcleo principal y un conjunto de capacidades auxiliares.

El núcleo representa el sistema principal. Recibe las solicitudes, controla el procesamiento, coordina las capacidades disponibles y entrega el resultado final.

Las capacidades auxiliares. Cada una tiene una responsabilidad específica y aporta información o procesamiento cuando el núcleo lo necesita.

El sistema no deberá activar todos los componentes para cada solicitud. El núcleo seleccionará las capacidades necesarias de acuerdo con el tipo de entrada, la incertidumbre
detectada, la información disponible y los recursos requeridos.

3.1. Núcleo principal

El núcleo estará compuesto por:

API REST: recibe las solicitudes y entrega los resultados.

Núcleo de coordinación: organiza el flujo de procesamiento y decide qué capacidades utilizar.

Clasificador: determina la categoría del mensaje de commit.

Gestión de inferencias: controla las solicitudes y respuestas de los motores disponibles.

Persistencia: registra los resultados y la trazabilidad en PostgreSQL.

Seguridad: valida entradas, controla permisos y protege la información.

Despliegue: permite ejecutar y verificar la solución mediante una configuración reproducible.

Pruebas: comprueba el funcionamiento de cada componente y del sistema integrado.

El clasificador existente se conservará como punto de partida y línea de referencia. No será reemplazado sin una evaluación que justifique el cambio.

3.2. Capacidades auxiliares

Prueba 1: (Investigación y recuperación de información)

Responsabilidades:

Consultar fuentes técnicas y documentación pública.

Recuperar información relacionada con tecnologías, herramientas y cambios de software.

Obtener información complementaria cuando el mensaje no sea suficiente.

Conservar las referencias y procedencia de los documentos consultados.

Condición de activación:

Se utilizará cuando el núcleo identifique que necesita información externa o documentación que no está disponible localmente.

Restricciones:

No confiar automáticamente en el contenido de las páginas.

No permitir que una página externa modifique las instrucciones del sistema.

No ejecutar comandos ni código obtenido de Internet.

Conservar las fuentes utilizadas.

Limitar el número de consultas y el volumen de información descargada.

Prueba 2: ((Motor de análisis neuronal))

Responsabilidades:

Interpretar mensajes de commits.

Analizar relaciones semánticas.

Identificar posibles intenciones del cambio.

Proponer categorías cuando el análisis determinista no sea suficiente.

Proporcionar información complementaria para la decisión del núcleo.

Se evaluará el uso de Qwen2.5-0.5B-Instruct mediante llama.cpp en el entorno local.

También se podrá evaluar un endpoint externo autorizado cuando los recursos locales sean insuficientes.

El motor neuronal será un componente de apoyo y no tendrá autoridad automática para modificar las categorías, los datos de evaluación o las reglas del clasificador.

Prueba 3: (((Memoria y conocimiento documental)))

Responsabilidades:

Recuperar información técnica previamente validada.

Conservar documentación autorizada.

Registrar resultados de experimentos.

Mantener referencias a las fuentes consultadas.

Evitar búsquedas repetidas cuando ya exista información suficiente y vigente.

La memoria deberá distinguir entre información verificada, información pendiente de revisión y resultados experimentales.

No se almacenarán conversaciones o datos personales indiscriminadamente.

Prueba 4: [Procesamiento y análisis de entradas]

Responsabilidades:

Normalizar los mensajes.

Identificar el idioma cuando sea posible.

Preparar el texto para los diferentes motores.

Detectar prefijos convencionales.

Identificar características del mensaje.

Reconocer entradas incompletas o inválidas.

El procesamiento deberá conservar el mensaje original para garantizar su trazabilidad.

Prueba 5: [(Validación y control de resultados)]

Responsabilidades:

Comprobar que la categoría pertenece a la taxonomía permitida.

Detectar contradicciones entre el mensaje, el contexto y la clasificación propuesta.

Verificar que las respuestas respeten los datos originales.

Identificar resultados con evidencia insuficiente.

Permitir que el sistema se abstenga de clasificar cuando no exista suficiente confianza.

La validación no deberá confundir una respuesta bien redactada con una clasificación correcta.

Prueba 6: [((Experimentación y evaluación))]

Responsabilidades:

Ejecutar pruebas controladas.

Comparar el clasificador original con las versiones experimentales.

Medir los resultados de cada capacidad auxiliar.

Identificar errores recurrentes.

Proponer mejoras justificadas.

Conservar los resultados y las condiciones de cada experimento.

Las mejoras propuestas deberán aprobarse mediante pruebas antes de incorporarse al núcleo principal.

4. Flujo integrado de funcionamiento

El flujo general será el siguiente:

El usuario envía un mensaje de commit mediante la API.

El núcleo valida la entrada.

El módulo de procesamiento prepara el mensaje sin perder su contenido original.

El clasificador inicial realiza una primera evaluación.

El núcleo analiza si la evidencia es suficiente.

Si se necesita apoyo, selecciona las capacidades auxiliares correspondientes.

El motor neuronal, la memoria o la investigación externa aportan información según el caso.

El validador contrasta la propuesta con las reglas y evidencias disponibles.

El núcleo determina si puede entregar una categoría o si debe abstenerse.

La API devuelve el resultado.

La inferencia y su trazabilidad se registran en PostgreSQL.

No todas las solicitudes necesitarán investigación externa o inferencia neuronal.

El sistema deberá resolver directamente los casos que pueda procesar con sus mecanismos existentes.

5. Criterios para seleccionar las capacidades auxiliares

Situación

Capacidad que puede intervenir

Mensaje claro con prefijo reconocido

Clasificador principal

Mensaje sin prefijo

Análisis semántico

Mensaje en otro idioma

Procesamiento multilingüe y análisis semántico

Falta información técnica

Investigación documental

Existe documentación previamente validada

Memoria de conocimiento

Resultados contradictorios

Validación y control

Error recurrente del clasificador

Experimentación y evaluación

Entrada inválida

Validación del núcleo

La selección deberá basarse en condiciones definidas y verificables. No se permitirá activar herramientas externas sin una justificación relacionada con la solicitud.

6. Comunicación entre componentes

Los componentes se comunicarán mediante interfaces definidas y estructuras de datos controladas.

La API será el punto de entrada y salida del sistema.

El núcleo coordinará las operaciones internas.

Los motores de inferencia se utilizarán mediante adaptadores, evitando que el clasificador dependa directamente de un proveedor o modelo específico.

La base de datos conservará los registros de inferencia, las versiones utilizadas y la información necesaria para reproducir las evaluaciones.

La investigación externa entregará documentos y referencias, no instrucciones ejecutables.

Se buscará que cada componente pueda probarse individualmente y sustituirse justificadamente sin reconstruir toda la aplicación.

7. Seguridad y control

La arquitectura aplicará los siguientes principios:

Validación de todas las entradas.

Protección de credenciales mediante variables de entorno.

Privilegios mínimos para PostgreSQL.

Separación entre información pública y datos internos.

Límites de tiempo y tamaño para consultas externas.

Control de las fuentes utilizadas.

Protección frente a instrucciones maliciosas contenidas en documentos externos.

Prohibición de ejecutar código generado por los motores de IA.

Registro de errores y operaciones relevantes.

Autorización explícita para acciones que puedan modificar archivos o configuraciones.

Los componentes auxiliares no podrán modificar directamente el núcleo ni la colección de evaluación.

8. Arquitectura de bajo consumo

El entorno de experimentación incluye un Acer Aspire 4253 con procesador AMD E-350 y 2 GB de RAM.

Se utilizará Ubuntu mediante WSL 1 para los experimentos locales que sean viables.

El modelo Qwen2.5-0.5B-Instruct cuantizado Q3_K_M se considera actualmente un motor experimental local, no una capacidad cuya precisión se encuentre demostrada.

Se priorizarán:

Ejecución de un proceso exigente a la vez.

Uso controlado de hilos de CPU.

Consultas externas limitadas.

Procesamiento de fragmentos pequeños.

Evitar servicios innecesarios en segundo plano.

Separar las pruebas locales de los servicios externos.

Medir el consumo de memoria y el rendimiento antes de ampliar el contexto o incorporar otros modelos.

Las capacidades que superen los recursos del equipo podrán evaluarse mediante servicios externos autorizados.

La arquitectura deberá conservar la posibilidad de funcionar sin el motor neuronal local cuando este no esté disponible.

9. Plan de experimentación

El desarrollo de capacidades se determinará mediante pruebas reales.

Cada experimento deberá registrar:

Identificador.

Objetivo.

Fecha.

Versión del sistema.

Datos de entrada.

Resultado esperado.

Resultado obtenido.

Evidencias.

Errores identificados.

Recursos consumidos.

Conclusión.

Decisión técnica.

9.1. Experimento 01: línea base del clasificador

Objetivo:

Medir el comportamiento del clasificador existente antes de incorporar nuevas capacidades.

Pruebas:

Mensajes con prefijos convencionales.

Mensajes sin prefijos.

Mensajes ambiguos.

Mensajes cortos y largos.

Diferentes categorías.

Métricas:

Aciertos.

Errores.

Precisión.

Exhaustividad.

F1 por categoría.

Matriz de confusión.

Casos sin clasificación.

Los datos de evaluación deberán permanecer separados de los datos utilizados para desarrollar mejoras.

9.2. Experimento 02: comprensión semántica

Objetivo:

Determinar si un motor neuronal aporta mejoras reales sobre el análisis inicial.

Pruebas:

Mensajes sin prefijos.

Mensajes con vocabulario técnico.

Mensajes en diferentes idiomas.

Mensajes ambiguos.

Mensajes con expresiones equivalentes.

Se compararán los resultados del clasificador original y del análisis neuronal sobre los mismos ejemplos.

9.3. Experimento 03: investigación externa

Objetivo:

Determinar si la recuperación de documentación externa aporta información útil para resolver casos que requieren contexto técnico.

Pruebas:

Recuperación de documentación.

Identificación de fuentes.

Eliminación de resultados irrelevantes.

Contraste de información.

Detección de información insuficiente.

Comportamiento cuando no existe conexión a Internet.

La investigación no se considerará exitosa solamente porque haya devuelto páginas. Se evaluará si la información recuperada mejora una decisión verificable.

9.4. Experimento 04: memoria documental

Objetivo:

Evaluar si la información previamente validada permite mejorar la recuperación de conocimiento y reducir consultas repetidas.

Pruebas:

Almacenamiento de documentos.

Recuperación de información.

Conservación de fuentes.

Identificación de documentos desactualizados.

Separación de información verificada y experimental.

9.5. Experimento 05: validación y control

Objetivo:

Determinar si los mecanismos de verificación reducen errores de clasificación y resultados contradictorios.

Pruebas:

Categorías no permitidas.

Resultados contradictorios.

Evidencia insuficiente.

Mensajes ambiguos.

Propuestas neuronales incorrectas.

Se comprobará que el sistema pueda abstenerse cuando no tenga evidencia suficiente.

9.6. Experimento 06: integración completa

Objetivo:

Evaluar el funcionamiento del tronco principal con sus capacidades auxiliares.

Se compararán:

Clasificador original.

Clasificador con análisis neuronal.

Clasificador con recuperación documental.

Clasificador con validación.

Arquitectura integrada.

La comparación utilizará los mismos conjuntos de prueba y condiciones equivalentes.

9.7. Experimento 07: rendimiento y estabilidad

Objetivo:

Medir el costo de incorporar las capacidades auxiliares.

Indicadores:

Tiempo de respuesta.

Uso de CPU.

Memoria RAM.

Temperatura observada.

Errores de ejecución.

Disponibilidad de servicios.

Comportamiento ante pérdida de conexión.

Tiempo de recuperación.

Se registrarán las condiciones del equipo y no se presentarán estimaciones como mediciones reales.

10. Integración con las actividades de aprendizaje del SENA

Actividad

Aplicación en la arquitectura

AA1. Preparación

Documentación del entorno, herramientas, requisitos y caracterización de los motores.

AA2. Desarrollo

API, núcleo coordinador, clasificador, inferencia y PostgreSQL.

AA3. Despliegue

Contenedorización, configuración reproducible e integración continua.

AA4. Evaluación

Pruebas funcionales, experimentales, rendimiento y análisis de resultados.

AA5. Cierre

Manual técnico, informe, respaldo, restauración y versión final.

Las capacidades experimentales se incorporarán de acuerdo con su utilidad y viabilidad, sin reemplazar los requisitos obligatorios de la guía.

11. Criterios para aprobar una nueva capacidad

Una capacidad auxiliar solamente podrá incorporarse al sistema principal cuando:

Tenga una responsabilidad claramente definida.

Exista un problema real que justifique su incorporación.

Se haya implementado una prueba individual.

Se haya comprobado su funcionamiento.

Aporte un beneficio medible o una capacidad necesaria.

Sus costos de procesamiento sean conocidos.

Respete las políticas de seguridad.

No deteriore injustificadamente las capacidades existentes.

Tenga documentación y trazabilidad.

Si una capacidad no aporta beneficios demostrables, se mantendrá como experimento o se descartará justificadamente.

12. Control de versiones y reproducibilidad

Cada modificación deberá conservar:

Identificación de la versión del clasificador.

Versión del motor neuronal.

Configuración utilizada.

Versión de los datos de prueba.

Resultados anteriores y posteriores.

Historial de cambios en GitHub.

Las pruebas de evaluación no se modificarán para favorecer una versión nueva.

Los cambios se realizarán de forma gradual, con pruebas posteriores y registro de las decisiones técnicas.

13. Resultado esperado

Se espera desarrollar una solución integrada de clasificación de commits que pueda utilizar diferentes capacidades especializadas para mejorar su funcionamiento.

El resultado deberá demostrar:

Coordinación entre componentes.

Clasificación verificable.

Uso justificado de inteligencia artificial.

Recuperación controlada de información.

Memoria documental trazable.

Validación de resultados.

Seguridad.

Uso eficiente de recursos.

Evaluación experimental reproducible.

La calidad de la solución se determinará mediante resultados obtenidos y evidencias, no por la cantidad de componentes o tecnologías incorporadas.

14. Estado del documento

Este documento establece el diseño propuesto de la arquitectura integrada.

No representa una declaración de que todas las capacidades se encuentren implementadas.

La implementación se realizará por etapas, comenzando con la verificación de la línea base, el diseño de las interfaces y la identificación de las capacidades que aporten mayor valor.

Autor: Jose Jamir Poloche Vargas
