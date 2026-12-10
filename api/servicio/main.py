from fastapi import FastAPI, HTTPException

from . import config, logica
from .esquemas import Consulta, Respuesta, ErrorRespuesta
from .errores import registrar

app = FastAPI(
    title="Asistente de gestión de proyectos",
    version="0.1.0",
    description="Analiza información simulada de proyectos y propone acciones con sus fuentes.",
)
registrar(app)

ERRORES = {
    404: {"model": ErrorRespuesta, "description": "El proyecto no existe."},
    422: {"model": ErrorRespuesta, "description": "Entrada inválida."},
    500: {"model": ErrorRespuesta, "description": "Error interno inesperado."},
}


@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio",
         responses={500: ERRORES[500]})
def salud():
    """Comprueba que la API está disponible."""
    return {"estado": "ok", "entorno": config.entorno(),
            "modelo": "configurado" if config.modelo_configurado() else "sin clave"}


@app.post("/analisis", response_model=Respuesta, tags=["analisis"],
          summary="Analizar un proyecto", responses=ERRORES)
def analizar(consulta: Consulta):
    """Devuelve hallazgos, recomendaciones y fuentes del proyecto solicitado."""
    resultado = logica.responder(consulta.proyecto_id, consulta.pregunta)
    if resultado is None:
        raise HTTPException(status_code=404, detail=f"No se encontró el proyecto {consulta.proyecto_id}.")
    hallazgos, recomendaciones, fuentes = resultado
    return Respuesta(hallazgos=hallazgos, recomendaciones=recomendaciones, fuentes=fuentes)
