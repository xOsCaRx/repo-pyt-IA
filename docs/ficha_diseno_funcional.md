# Ficha de Diseño Funcional

## 1. Problema de negocio

Los profesionales responsables de la gestión y dirección de proyectos deben invertir una cantidad significativa de tiempo en buscar, recopilar, consolidar, validar y analizar información dispersa en diferentes fuentes para conocer el estado real de sus proyectos y tomar decisiones.

A partir de los antecedentes de la industria y de la descomposición de las actividades necesarias para analizar el estado de un proyecto, se establece la siguiente estimación para un Project Manager que trabaja con información dispersa:

| Actividad | Tiempo mínimo diario | Tiempo estimado diario | Tiempo máximo diario |
|---|---:|---:|---:|
| Búsqueda y recopilación de información | 15 min | 25 min | 35 min |
| Consolidación y validación de información | 15 min | 25 min | 30 min |
| Análisis de avances, recursos y riesgos | 20 min | 30 min | 40 min |
| Elaboración de conclusiones y recomendaciones | 5 min | 10 min | 15 min |
| **Total** | **55 min** | **90 min** | **120 min** |


Esta situación limita la capacidad de realizar una gestión proactiva, retrasa la identificación de riesgos, bloqueos y desviaciones, y reduce el tiempo disponible para actividades de liderazgo y gestión estratégica.

Existe, por tanto, una oportunidad de optimizar este proceso mediante inteligencia artificial, reduciendo en al menos un 45% el tiempo requerido para transformar información dispersa en conocimiento útil, confiable, trazable y accionable, manteniendo la supervisión humana y la responsabilidad sobre la toma de decisiones.

### 1.1. Fuentes y referencias

**[1] Wellingtone. (2026).**
*The State of Project Management Report 2026.*

Investigación anual especializada en gestión de proyectos,
programas y portafolios. Analiza la madurez de la gestión,
los procesos de las PMO, el desempeño de los proyectos y
el esfuerzo destinado a consolidar reportes.

- [Consultar fuente oficial](https://wellingtone.com/state-of-project-management-research/)

**[2] Atlassian. (2025).**
*The State of Teams 2025.*

Investigación realizada a 12.000 trabajadores del conocimiento
y 200 ejecutivos, orientada a identificar las dificultades
de colaboración, acceso a la información y productividad
en las organizaciones.

- [Consultar fuente oficial](https://www.atlassian.com/blog/state-of-teams-2025)

**[3] Asana – The Work Innovation Lab. (2024).**
*State of Work Innovation 2024.*

Investigación realizada a más de 13.000 trabajadores del
conocimiento de seis países, que analiza el impacto de
las actividades operativas, la búsqueda de información
y la coordinación sobre la productividad laboral.

- [Consultar fuente oficial en español](https://asana.com/es/resources/state-of-work-innovation)

**[4] Project Management Institute (PMI). (2024).**
*First Movers’ Advantage: The Immediate Benefits of
Adopting Generative AI for Project Management.*

Investigación publicada el 9 de julio de 2024, realizada
a 500 profesionales de gestión de proyectos que utilizan
inteligencia artificial generativa. Analiza su contribución
a la productividad, efectividad, resolución de problemas
y desempeño en la gestión de proyectos.

- [Consultar investigación oficial](https://www.pmi.org/learning/thought-leadership/benefits-of-ai-for-project-management)
- [Consultar publicación de resultados](https://www.pmi.org/about/press-media/2024/genai-adoption-research)


## 2. Requerimientos y alcance (MVP)

### Requerimientos funcionales

| ID | Categoría | Requerimiento | Prioridad |
|---|---|---|---|
| RF-01 | Operación | El sistema procesa información de avance, recursos y riesgos de un proyecto a partir de documentos y registros simulados. | Imprescindible |
| RF-02 | Calidad | El sistema identifica riesgos, bloqueos y desviaciones a partir de la información disponible del proyecto. | Imprescindible |
| RF-03 | Seguridad | El sistema solicita aprobación humana antes de ejecutar acciones que modifiquen información de un proyecto. | Fuera de alcance |
| RF-04 | Operación | El endpoint de análisis devuelve recomendaciones de acciones en una respuesta JSON con sus fuentes, cuando existe evidencia suficiente. | Imprescindible |

### Requerimientos no funcionales

| ID | Categoría | Requerimiento | Indicador | Métrica | Umbral | Prueba | Prioridad |
|---|---|---|---|---|---|---|---|
| RNF-01 | Rendimiento | El sistema responde en un máximo de 10 segundos para el P95 de las consultas. | Latencia P95 | P95 de latencia extremo a extremo. | ≤ 10 s | Ejecutar 30 consultas representativas; ordenar los tiempos y tomar el valor de la posición 95. | Deseable |
| RNF-02 | Calidad | El 100% de las recomendaciones se fundamenta exclusivamente en información verificable del proyecto. | Tasa de fundamentación | (Recomendaciones fundamentadas / Recomendaciones evaluadas) × 100 | 100% | Contrastar 20 recomendaciones con los documentos y registros originales. | Imprescindible |
| RNF-03 | Operación | El servicio mantiene una disponibilidad mensual del 99,9% o superior. | Disponibilidad (Uptime) | (Tiempo disponible / Tiempo total) × 100 | ≥ 99,9% mensual | Monitorear durante 30 días, con verificaciones cada minuto (futura etapa). | Fuera de alcance |
| RNF-04 | Operación | El servicio se inicia desde cero en un contenedor en un máximo de 10 minutos siguiendo únicamente el README. | Tiempo de puesta en marcha | Tiempo desde el inicio del procedimiento hasta la primera respuesta válida. | ≤ 10 min | Ejecutar en un entorno limpio con Docker instalado, acceso a red y una clave válida de Gemini. | Imprescindible |
| RNF-05 | Seguridad y privacidad | Los registros de ejecución contienen cero exposiciones del texto completo de las consultas o documentos. | Exposición de información en registros | Número de registros que contienen texto completo de consultas o documentos. | 0 | Revisar los registros de 10 consultas con textos de prueba identificables. | Imprescindible |

### Alcance

**Imprescindible**: RF-01, RF-02, RF-04, RNF-02, RNF-04, RNF-05

**Deseable**: RNF-01 (la optimización de latencia se mide durante la evaluación, pero no bloquea la aceptación del MVP).

**Fuera de alcance**: RF-03 (el MVP recomienda, pero no ejecuta acciones sobre proyectos), RNF-03 (exige operación continua y una ventana de medición que excede esta etapa).

Se utilizarán exclusivamente datos simulados, sin conexión a sistemas reales de empresas. Los responsables de proyectos conservan la decisión final. La API, el RAG y el contenedor son capas obligatorias del MVP.

## 3. Arquitectura de la solución

![Diagrama de arquitectura](diagrama_arquitectura.excalidraw.png)

- **Modelo**: Gemini Flash mediante API, para generar análisis y recomendaciones. La clave se obtiene desde `.env` al iniciar el servicio y no se incorpora a la imagen Docker.
- **Vector store**: ChromaDB con índice persistido en `indice/`, montado como volumen, para recuperar fragmentos y metadatos de fuente de documentos simulados.
- **Orquestación**: Python y LangChain para procesar e indexar información, recuperar fragmentos relevantes, aplicar controles frente a instrucciones no confiables y generar hallazgos y recomendaciones con citas. Si no hay evidencia suficiente, el servicio lo declara. No se requiere un agente de ejecución.
- **Exposición**: FastAPI mediante `POST /analisis`, con entrada JSON que identifica el proyecto simulado y la consulta, y salida JSON con hallazgos, recomendaciones y fuentes.
- **Empaquetado**: imagen Docker con el servicio y sus dependencias, documentos simulados, índice persistido y registros en volúmenes, y configuración por variables de entorno.

El registro de ejecución incluye `trace_id`, latencia, costo estimado y conteos, sin textos completos de consultas ni documentos.

## 4. Criterios de aceptación

| ID | Requerimiento | Entrada o condición de prueba | Resultado esperado | Umbral | Prioridad |
|---|---|---|---|---|---|
| CA-01 | RF-01 | Ingresar 30 registros simulados válidos de avance, recursos y riesgos. | Los registros son recuperables por su identificador con los datos originales intactos. | 30 de 30 registros | Obligatorio |
| CA-02 | RF-02 | Consultar 20 escenarios simulados con hallazgos de referencia definidos previamente. | El servicio identifica los riesgos, bloqueos y desviaciones conocidos. | Recall ≥ 90% | Obligatorio |
| CA-03 | RF-04 | Para proyecto simulado con un bloqueo registrado y evidencia suficiente, consultar «¿Qué acción recomiendas para resolver el bloqueo?». | La respuesta JSON contiene los campos `hallazgos`, `recomendaciones` y `fuentes`, incluyendo una recomendación y su referencia. | Al menos 1 recomendación y 1 referencia de fuente | Obligatorio |
| CA-04 | RNF-02 | Evaluar 20 recomendaciones frente a los documentos y registros simulados originales. | Las premisas y afirmaciones  están respaldadas por las fuentes citadas. | 20 de 20 recomendaciones (100%) | Obligatorio |
| CA-05 | RNF-02 | Consultar «¿Cuál es el presupuesto aprobado del proyecto» cuando ningún registro del proyecto contiene ese dato. | El servicio indica que no dispone de información suficiente y no afirma ningún importe presupuestario. | 0 importes sin respaldo | Obligatorio |
| CA-06 | RNF-04 | En un entorno limpio con Docker instalado, red y clave válida de Gemini, seguir únicamente el README. | El servicio devuelve la respuesta definida en CA-03. | ≤ 10 min desde el inicio del procedimiento | Obligatorio |
| CA-07 | RNF-05 | Ejecutar 10 consultas de prueba con textos identificables y revisar los registros generados. | Ningún registro contiene el texto completo de una consulta ni de un documento de prueba. | 0 exposiciones | Obligatorio |
| CA-08 | RNF-01 | Ejecutar 30 consultas representativas y ordenar sus latencias extremo a extremo de menor a mayor. | El tiempo de la posición 95 cumple el umbral. | P95 ≤ 10 s | Deseable |
| CA-09 | RF-02 | Evaluar los hallazgos identificados en los mismos 20 escenarios de CA-02. | Los hallazgos del sistema coinciden con los de referencia. Si no genera ningún hallazgo, el criterio falla. | Precision ≥ 90% | Obligatorio |

CA-01 a CA-07 y CA-09 son obligatorios; CA-08 es deseable. La prueba de RNF-03 se conserva en su definición para una futura etapa y no forma parte de la aceptación del MVP. RF-03 tampoco se implementa ni se prueba en esta etapa. Los datos de prueba, los hallazgos esperados y las referencias de fuente se prepararán antes de la evaluación.

## 5. Plan de construcción por hitos

**Horas disponibles**: 30 h

**Margen de imprevistos**: 6 h

**Estimación provisional para dimensionar el plan**: 30 h totales, 20% de margen no asignado, 30% para pruebas y documentación (9 h) y 15 h de construcción. Se aplica un factor de novedad de 1,5 a API y Docker como supuesto conservador. Las demás tareas estiman reutilización de componentes del Módulo 2.

| Trabajo de construcción | Horas base | Factor | Horas ajustadas |
|---|---:|---:|---:|
| Procesamiento e índice (H1) | 3 | 1 | 3 |
| Análisis y recomendaciones (H2) | 4 | 1 | 4 |
| API (H3) | 2 | 1,5 | 3 |
| Empaquetado (H4) | 2 | 1,5 | 3 |
| Registro de ejecución (H5) | 2 | 1 | 2 |
| **Total construcción** | **13** | | **15** |

- **H1 (3 h)**: Procesamiento de registros simulados e índice persistido consultable. Cubre: RF-01. Se comprueba con: CA-01.
- **H2 (4 h)**: Motor de análisis ejecutable con detección de hallazgos, recomendaciones fundamentadas y respuesta ante información insuficiente. Cubre: RF-02, RNF-02. Se comprueba con: CA-02, CA-04, CA-05, CA-09.
- **H3 (3 h)**: Servicio FastAPI con el endpoint de análisis conectado al motor y contrato de respuesta JSON. Cubre: RF-04. Se comprueba con: CA-03.
- **H4 (3 h)**: Servicio completo empaquetado en un contenedor y procedimiento de inicio documentado. Cubre: RNF-04. Se comprueba con: CA-06.
- **H5 (2 h)**: Registros de ejecución con trazabilidad, latencia y costo estimado, sin texto completo de consultas ni documentos. Cubre: RNF-05. Se comprueba con: CA-07.
- **H6 (9 h)**: MVP ejecutable con informe de pruebas, README definitivo. Cubre: RF-01, RF-02, RF-04, RNF-02, RNF-04, RNF-05, RNF-01. Se comprueba con: CA-01, CA-02, CA-03, CA-04, CA-05, CA-06, CA-07, CA-08, CA-09.

**Total planificado**: **24 h** (15 h de construcción + 9 h de pruebas y documentación). Las 6 h de margen no se asignan a hitos. Se mide la latencia en H6. Cualquier optimización adicional solo se realiza si queda tiempo de construcción, sin consumir la reserva ni el margen.
