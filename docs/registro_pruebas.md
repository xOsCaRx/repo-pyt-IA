# Registro de pruebas de la API

Resultado: 14 de 14 casos cumplidos

Alcance: API con datos simulados. No acredita la calidad ni la latencia del RAG real.

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | CA-03 (parcial): recomendación para un bloqueo | POST /analisis {"proyecto_id": "PRJ-001", "pregunta": "... | 200 | 200 | PASA |
| V-02 | CA-05 (simulado): presupuesto sin evidencia | POST /analisis {"proyecto_id": "PRJ-001", "pregunta": "... | 200 | 200 | PASA |
| V-03 | Disponibilidad del servicio | GET /salud | 200 | 200 | PASA |
| V-04 | Consulta de avance del proyecto | POST /analisis {"proyecto_id": "PRJ-001", "pregunta": "... | 200 | 200 | PASA |
| I-01 | Falta el campo pregunta | POST /analisis {"proyecto_id": "PRJ-001"} | 422 | 422 | PASA |
| I-02 | Pregunta vacía | POST /analisis {"proyecto_id": "PRJ-001", "pregunta": "... | 422 | 422 | PASA |
| I-03 | Pregunta con solo espacios | POST /analisis {"proyecto_id": "PRJ-001", "pregunta": "... | 422 | 422 | PASA |
| I-04 | Pregunta demasiado larga | POST /analisis {"proyecto_id": "PRJ-001", "pregunta": "... | 422 | 422 | PASA |
| I-05 | Pregunta de tipo incorrecto | POST /analisis {"proyecto_id": "PRJ-001", "pregunta": 1... | 422 | 422 | PASA |
| I-06 | JSON mal formado | POST /analisis {"pregunta":  | 422 | 422 | PASA |
| I-07 | Identificador de proyecto inválido | POST /analisis {"proyecto_id": "ABC", "pregunta": "¿Cuá... | 422 | 422 | PASA |
| I-08 | Proyecto inexistente | POST /analisis {"proyecto_id": "PRJ-999", "pregunta": "... | 404 | 404 | PASA |
| I-09 | Método no permitido | GET /analisis | 405 | 405 | PASA |
| I-10 | Ruta inexistente | GET /ruta-inexistente | 404 | 404 | PASA |
