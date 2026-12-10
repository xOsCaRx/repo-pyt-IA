from pathlib import Path
import json
import os
import urllib.error
import urllib.request
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

#127.0.0.1:8000
#Busca en las variables de entorno (venv, o en las que le pasemos a través de la Dockerfile/compose)
API_URL = os.environ.get("API_URL", "http://api:8000") #api el nombre del contenedor de mi backend
app = FastAPI(title="Interfaz de gestión de proyectos")

@app.get("/", response_class=HTMLResponse)
def inicio():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")

#Endpoint para revisar que la conexión sea la correcta
@app.get("/salud")
def salud():
    return {"estado": "ok", "api": API_URL}

@app.get("/preguntar")
def preguntar(texto: str, proyecto_id: str):
    datos = json.dumps({"pregunta": texto, "proyecto_id": proyecto_id}).encode()
    peticion = urllib.request.Request(
        API_URL + "/analisis",
        data=datos,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(peticion, timeout=5) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return JSONResponse(json.loads(e.read()), status_code=e.code)
    except OSError:
        return JSONResponse(
            {"codigo": "api_no_disponible", "mensaje": "No se pudo contactar a la API."},
            status_code=502,
        )
