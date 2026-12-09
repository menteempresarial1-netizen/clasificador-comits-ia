# Evaluacion inicial del clasificador

# 1. Objetivo

Registrar el comportamiento inicial del clasificador antes de modificar sus reglas, incorporar nuevas categorias o implementar mecanismos de aprendizaje.

# 2. Conjunto evaluado

- Mensajes evaluados: 30
- Idiomas incluidos: 9
- Aciertos: 17
- Errores: 13
- Precision observada: 56.67%

# 3. Resultados por idioma

| Idioma | Aciertos | Total | Precision |
|---|---:|---:|---:|
| Espanol | 5 | 5 | 100% |
| Ingles | 3 | 5 | 60% |
| Chino | 2 | 5 | 40% |
| Ruso | 2 | 5 | 40% |
| Arabe | 1 | 2 | 50% |
| Frances | 1 | 2 | 50% |
| Portugues | 1 | 2 | 50% |
| Japones | 1 | 2 | 50% |
| Coreano | 1 | 2 | 50% |

# 4. Resultados por tipo de entrada

| Tipo de entrada | Aciertos | Total | Precision |
|---|---:|---:|---:|
| Con prefijo convencional | 12 | 12 | 100% |
| Sin prefijo | 5 | 18 | 27.78% |

# 5. Problemas identificados

1. El motor tiene vocabulario limitado principalmente al espanol.
2. La expresion regular actual no reconoce adecuadamente todos los sistemas de escritura.
3. El motor no interpreta el significado general de los mensajes.
4. Los mensajes sin prefijo presentan una tasa elevada de clasificacion incorrecta.
5. El clasificador todavia no implementa las once categorias convencionales definidas en la documentacion.

# 6. Limitaciones de esta evaluacion

Los 30 mensajes utilizados son ejemplos preparados para una primera evaluacion diagnostica. No constituyen una muestra estadistica de todos los commits existentes.

Los resultados no deben interpretarse como una medicion universal de precision.

# 7. Decisiones

- Conservar el clasificador actual sin modificaciones durante esta etapa.
- Ampliar el conjunto de evaluacion con mensajes reales y verificables.
- Incorporar ejemplos de las once categorias.
- Evaluar idiomas y sistemas de escritura diferentes.
- Medir los errores antes de modificar el motor.
- Mantener una referencia que permita comparar futuras versiones.

# 8. Estado

Primera linea base registrada.

El motor todavia requiere mejoras de cobertura linguistica, reconocimiento semantico y clasificacion de categorias adicionales.
