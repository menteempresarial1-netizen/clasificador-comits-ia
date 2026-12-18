# Evaluacion inicial del clasificador

# 1. Objetivo

Registrar el comportamiento del motor antes de iniciar nuevas modificaciones. Esta linea base permite comparar futuras versiones sin confundir pruebas funcionales con precision de clasificacion.

# 2. Conjunto evaluado

- Mensajes evaluados: 30
- Idiomas incluidos: 9
- Aciertos: 19
- Errores: 11
- Precision observada: 63.33%
- Fuente de la medicion: GitHub Actions, ejecucion 50215189303.
- Commit evaluado: 2cde4bf9c628bf3477239acb86bf2a4bf17c4789e6d13afd8678b20a9cdcb4ba.

# 3. Resultados por idioma

| Idioma | Aciertos | Total | Precision |
|---|---:|---:|---:|
| Espanol | 5 | 5 | 100% |
| Ingles | 4 | 5 | 80% |
| Chino | 2 | 5 | 40% |
| Ruso | 2 | 5 | 40% |
| Arabe | 1 | 2 | 50% |
| Frances | 2 | 2 | 100% |
| Portugues | 1 | 2 | 50% |
| Japones | 1 | 2 | 50% |
| Coreano | 1 | 2 | 50% |

# 4. Resultados por tipo de entrada

| Tipo de entrada | Aciertos | Total | Precision |
|---|---:|---:|---:|
| Con prefijo convencional | 12 | 12 | 100% |
| Sin prefijo | 7 | 18 | 38.89% |

# 5. Errores observados

| Idioma | Mensaje | Esperado | Obtenido |
|---|---|---|---|
| Ingles | add automated tests | test | otros |
| Chino | 修复登录验证错误 | fix | otros |
| Chino | 添加自动化测试 | test | otros |
| Chino | 重构数据库服务 | refactor | otros |
| Ruso | добавить новую функцию | feat | otros |
| Ruso | добавить автоматические тесты | test | otros |
| Ruso | реорганизовать структуру проекта | refactor | otros |
| Arabe | إصلاح خطأ تسجيل الدخول | fix | otros |
| Portugues | corrigir erro de autenticação | fix | otros |
| Japones | ログインエラーを修正 | fix | otros |
| Coreano | 로그인 오류 수정 | fix | otros |

# 6. Problemas identificados

1. El motor reconoce correctamente los doce mensajes que contienen un prefijo convencional de las seis categorias implementadas.
2. Sin prefijo, la cobertura baja a 7 aciertos de 18 mensajes.
3. El vocabulario esta concentrado principalmente en espanol e ingles.
4. La expresion regular actual extrae palabras usando caracteres latinos y numeros; no segmenta adecuadamente otros sistemas de escritura.
5. La coincidencia por palabras puede producir empates. Por ejemplo, "add automated tests" contiene una señal de funcionalidad y otra de pruebas.
6. La taxonomia documenta once categorias convencionales, pero el motor actual implementa seis categorias principales y "otros".

# 7. Limitaciones de esta evaluacion

Los 30 mensajes son ejemplos diagnosticos preparados para comprobar comportamientos concretos. No constituyen una muestra estadistica representativa de todos los commits ni permiten afirmar precision universal por idioma.

Esta medicion se conserva como referencia. No se deben modificar sus etiquetas ni utilizar sus mensajes para ajustar reglas durante el desarrollo. Las mejoras se trabajaran con un conjunto de desarrollo independiente y despues se mediran contra esta linea base.

# 8. Decisiones

- Mantener este resultado como linea base historica.
- No modificar los 30 mensajes de evaluacion ni sus etiquetas durante el ajuste.
- Crear casos de desarrollo independientes para cada mejora.
- Incorporar cambios pequenos, justificables y cubiertos por pruebas.
- Medir nuevamente los 30 mensajes solo despues de cerrar cada version candidata.
- Mantener separadas las pruebas funcionales, el conjunto de desarrollo y la evaluacion diagnostica.

# 9. Estado

Linea base verificada en GitHub Actions: 19 aciertos de 30 mensajes (63.33%).

La siguiente etapa es ampliar la cobertura linguistica y resolver conflictos de clasificacion mediante cambios controlados y pruebas independientes.
