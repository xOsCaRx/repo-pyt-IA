CASOS = [
    {"id": "V-01", "descripcion": "CA-03 (parcial): recomendación para un bloqueo", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001", "pregunta": "¿Qué acción recomiendas para resolver el bloqueo?"}, "estado": 200, "contiene": "riesgos.txt"},
    {"id": "V-02", "descripcion": "CA-05 (simulado): presupuesto sin evidencia", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001", "pregunta": "¿Cuál es el presupuesto aprobado de PRJ-001?"}, "estado": 200, "contiene": '"fuentes":[]'},
    {"id": "V-03", "descripcion": "Disponibilidad del servicio", "metodo": "GET", "ruta": "/salud", "estado": 200, "contiene": '"estado":"ok"'},
    {"id": "V-04", "descripcion": "Consulta de avance del proyecto", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001", "pregunta": "¿Cuál es el avance?"}, "estado": 200, "contiene": "avance.txt"},
    {"id": "I-01", "descripcion": "Falta el campo pregunta", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001"}, "estado": 422, "contiene": "entrada_invalida"},
    {"id": "I-02", "descripcion": "Pregunta vacía", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001", "pregunta": ""}, "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-03", "descripcion": "Pregunta con solo espacios", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001", "pregunta": "   "}, "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-04", "descripcion": "Pregunta demasiado larga", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001", "pregunta": "a" * 600}, "estado": 422, "contiene": "at most 500 characters"},
    {"id": "I-05", "descripcion": "Pregunta de tipo incorrecto", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-001", "pregunta": 123}, "estado": 422, "contiene": "valid string"},
    {"id": "I-06", "descripcion": "JSON mal formado", "metodo": "POST", "ruta": "/analisis",
     "contenido": '{"pregunta": ', "estado": 422, "contiene": "JSON decode error"},
    {"id": "I-07", "descripcion": "Identificador de proyecto inválido", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "ABC", "pregunta": "¿Cuál es el avance?"}, "estado": 422, "contiene": "proyecto_id"},
    {"id": "I-08", "descripcion": "Proyecto inexistente", "metodo": "POST", "ruta": "/analisis",
     "json": {"proyecto_id": "PRJ-999", "pregunta": "¿Cuál es el avance?"}, "estado": 404, "contiene": "no_encontrado"},
    {"id": "I-09", "descripcion": "Método no permitido", "metodo": "GET", "ruta": "/analisis", "estado": 405, "contiene": "metodo_no_permitido"},
    {"id": "I-10", "descripcion": "Ruta inexistente", "metodo": "GET", "ruta": "/ruta-inexistente", "estado": 404, "contiene": "no_encontrado"},
]


def ejecutar_caso(cliente, caso):
    """Envía el caso de prueba al cliente FastAPI y devuelve si pasó, el código HTTP y el contenido de la respuesta."""
    if "contenido" in caso:
        r = cliente.request(
            caso["metodo"], caso["ruta"], content=caso["contenido"],
            headers={"Content-Type": "application/json"},
        )
    else:
        r = cliente.request(
            caso["metodo"], caso["ruta"], json=caso.get("json")
        )
    ok = r.status_code == caso["estado"] and caso["contiene"] in r.text
    return ok, r.status_code, r.text
