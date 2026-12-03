import logging

from fastapi.exceptions import RequestValidationError #422: Error de validación
from starlette.exceptions import HTTPException as StarletteHTTPException #404: Not found 405: Método incorrecto

from fastapi.responses import JSONResponse #construir manualmente la respuesta de HTTP con su código y JSON

logger = logging.getLogger("servicio") #Guarda en consola del servidor lo que pasa internamente

#Diccionario de códigos 
CODIGOS = {
    404: "no_encontrado",
    405: "metodo_no_permitido"
}

# Todas las funciones que tengan error sigan la siguiente estructura de JSON
def error(estado: int, codigo: str, mensaje: str, **extra): #**extra: validación incluyen los campos en los que existe el error
    contenido = {"codigo": codigo, "mensaje": mensaje, **extra}
    return JSONResponse(status_code=estado, content=contenido)

#Handler 1: 404 y 405
async def error_http(request, exc: StarletteHTTPException):
    #exc = status_code, detail
    codigo = CODIGOS.get(exc.status_code, f"http_{exc.status_code}")
    respuesta = error(exc.status_code, codigo, str(exc.detail))
    if exc.headers:
        respuesta.headers.update(exc.headers)
    return respuesta

#Handler 2: 422
async def entrada_invalida(request, exc: RequestValidationError):
    campos = []
    for e in exc.errors():
        partes = [p for p in e["loc"][1:] if isinstance(p, str)]
        campos.append(
            {
                "campo": ".".join(partes) or "cuerpo",
                "problema": e["msg"],
                # No incluyo e["input"] para no devolver ni loguear datos sensibles
            }
        )
        #campos = [ {"campo": "pedido_id", "problema": "String should match pattern '^PED-\\d{4}$'"} ]
    return error(
        422,
        "entrada_invalida",
        "La petición no cumple el formato esperado.",
        campos=campos,
    )

#Handler 3: 500 Internal Server Error 
async def error_interno(request, exc: Exception):
    # Registro el fallo real en el server para futura investigación y corrección
    logger.error(
        "error interno en %s %s: %s",
        request.method,
        request.url.path,
        type(exc).__name__,
    )
    # Al cliente le doy un mensaje genérico para no filtrar rutas, SQL ni contraseñas
    return error(500, "error_interno", "Ocurrió un error inesperado.")

def registrar(app):
    app.add_exception_handler(StarletteHTTPException, error_http)
    app.add_exception_handler(RequestValidationError, entrada_invalida)
    app.add_exception_handler(Exception, error_interno)