import json
import pytest
from fastapi.testclient import TestClient
from casos import CASOS, ejecutar_caso
from servicio.main import app

cliente = TestClient(app, raise_server_exceptions=False)


@pytest.mark.parametrize("caso", CASOS, ids=[c["id"] for c in CASOS])
def test_caso(caso):
    ok, estado, cuerpo = ejecutar_caso(cliente, caso)
    assert ok, (
        f"{caso['id']}: esperado {caso['estado']} con "
        f"{caso['contiene']!r}, obtenido {estado}: {cuerpo[:80]}"
    )
    # Verifica el contrato de la ficha además del fragmento esperado.
    datos = json.loads(cuerpo)
    if caso["id"].startswith("I-"):
        assert "codigo" in datos and "mensaje" in datos
    if estado == 200 and caso["ruta"] == "/analisis":
        assert set(datos) == {"hallazgos", "recomendaciones", "fuentes"}
    if caso["id"] == "V-01":
        assert datos["recomendaciones"] and datos["fuentes"] == ["riesgos.txt"]
        assert "[1]" in datos["recomendaciones"][0]
    if caso["id"] == "V-02":
        assert datos["recomendaciones"] == [] and datos["fuentes"] == []
        assert datos["hallazgos"] == ["No dispongo de información suficiente para responder la consulta."]
