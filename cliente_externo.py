import sys
import httpx2 as http
from casos import CASOS, ejecutar_caso


def main(base_url):
    with http.Client(base_url=base_url, timeout=10) as cliente:
        res = cliente.get("/salud")
        if res.status_code != 200:
            print(f"El servicio respondió con estado {res.status_code} en /salud.")
            return False
        cumplidos = 0
        for caso in CASOS:
            ok, estado, _ = ejecutar_caso(cliente, caso)
            veredicto = "PASA" if ok else "FALLA"
            print(f"{veredicto} {caso['id']} {caso['metodo']} {caso['ruta']} -> esperado {caso['estado']}, obtenido {estado}")
            cumplidos += 1 if ok else 0
    print(f"\n{cumplidos} de {len(CASOS)} casos cumplidos")
    return cumplidos == len(CASOS)


if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
    try:
        resultado = main(base)
    except http.ConnectError:
        sys.exit(f"No se pudo conectar a {base}. Arranca el servicio.")
    sys.exit(0 if resultado else 1)
