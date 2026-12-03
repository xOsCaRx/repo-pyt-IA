# Datos ficticios para probar el contrato HTTP (sin Gemini ni Chroma).
PROYECTOS = {
    "PRJ-001": [
        {
            "fuente": "avance.txt",
            "palabras": ("avance", "retraso", "desviación", "desviacion"),
            "texto": "El avance real es 55% y el planificado es 70%.",
            "recomendacion": "Revisar la desviación de 15 puntos porcentuales y ajustar la planificación con el líder del proyecto.",
        },
        {
            "fuente": "riesgos.txt",
            "palabras": ("bloqueo", "bloquead", "riesgo", "integración", "integracion"),
            "texto": "La integración está bloqueada por falta de acceso al ambiente de pruebas.",
            "recomendacion": "Gestionar el acceso al ambiente de pruebas con el responsable de infraestructura.",
        },
        {
            "fuente": "recursos.txt",
            "palabras": ("recursos", "capacidad", "disponibilidad"),
            "texto": "El equipo de pruebas dispone de 20 horas esta semana.",
            "recomendacion": "Priorizar las pruebas críticas dentro de la capacidad disponible.",
        },
    ],
}


def responder(proyecto_id, pregunta):
    # None indica que el proyecto no existe --> HTTP lo convierte en 404.
    documentos = PROYECTOS.get(proyecto_id)
    if documentos is None:
        return None

    # No es un RAG real ni una validación semántica.
    texto = pregunta.lower()
    hallazgos = []
    recomendaciones = []
    fuentes = []
    # No se dispone de datos de presupuesto en el MVP.
    if "presupuesto" not in texto and "importe" not in texto:
        for documento in documentos:
            if any(palabra in texto for palabra in documento["palabras"]):
                fuentes.append(documento["fuente"])
                cita = f"[{len(fuentes)}]"
                hallazgos.append(f"{documento['texto']} {cita}")
                recomendaciones.append(f"{documento['recomendacion']} {cita}")

    if not fuentes:
        hallazgos.append("No dispongo de información suficiente para responder la consulta.")

    return hallazgos, recomendaciones, fuentes
