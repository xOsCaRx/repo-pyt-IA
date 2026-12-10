# Asistente de gestión de proyectos

## Requisitos

- Docker Desktop o Docker Engine con Compose. Ejecutar `docker ps` y `docker compose version`.
- Puertos locales 8000 y 8080 libres; en macOS comprobar con `lsof -i :8000` y `lsof -i :8080`.
- Para verificadores: Python y entorno virtual activo (crear con `python -m venv .venv314` en la raíz y activar en macOS con `source .venv314/bin/activate` antes de entrar en api). Ejecutar `pip install -r requirements-dev.txt` desde la carpeta api.

## Configuración

Conserva el archivo de configuración de la raíz. Comprueba que la plantilla `../.env.example` documente las variables de esta API. Si no existe un archivo local de configuración, copiar `cp ../.env.example ../.env`. No sobrescribir uno existente ni subirlo a Git.

- `ENTORNO`: configuración, desarrollo por defecto.
- `API_URL`: dirección interna de la API, fijada en Compose como http://api:8000. 

## Cómo arrancar

Desde la raíz del repositorio, entra en la carpeta api (`cd api`). Todos los comandos siguientes se ejecutan allí, con el entorno virtual de la raíz activo.

```bash
docker compose --env-file ../.env -f compose.yaml config --quiet
docker compose --env-file ../.env -f compose.yaml up -d --build
```

API: http://127.0.0.1:8000/docs y http://127.0.0.1:8000/salud.
Interfaz: http://127.0.0.1:8080.

## Cómo comprobar que funciona

1. Ejecutar `docker compose --env-file ../.env -f compose.yaml ps`: ambos servicios deben estar healthy.
2. Abrir la interfaz, ingresar PRJ-001 y preguntar "¿Cuál es el avance?". Debe aparecer 55% de avance real y 70% planificado, una recomendación y la fuente de avance (identificador simulado, no un archivo físico).


## Cómo detener

```bash
docker compose --env-file ../.env -f compose.yaml down
docker compose --env-file ../.env -f compose.yaml ps -a
```

No deben quedar contenedores. Las imágenes se conservan.

## Problemas frecuentes

- Puerto ocupado: cerrar el proceso que lo usa. Si se cambia un puerto, actualizar Compose, README y el verificador.
- API sin clave: normal para esta prueba. Si se modifica la configuración, recrear con `docker compose --env-file ../.env -f compose.yaml up -d`.
- Error 502: revisar `docker compose --env-file ../.env -f compose.yaml logs api` y comprobar que la interfaz usa http://api:8000.
- Fallo de arranque: revisar `docker compose --env-file ../.env -f compose.yaml logs`. Para validar configuración usar siempre `docker compose --env-file ../.env -f compose.yaml config --quiet`, evitando imprimir secretos.