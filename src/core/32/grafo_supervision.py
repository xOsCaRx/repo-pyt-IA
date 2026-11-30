from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

HUELLA_ANTERIOR = "f95e72592047"
HUELLA_NUEVA = "de13f112ccda"


class EstadoDespliegue(TypedDict):
    huella_nueva: str
    huella_activa: str
    aprobado: bool


def proponer(estado: EstadoDespliegue):
    print("Versión propuesta:", estado["huella_nueva"])
    return {}


def supervisar(estado: EstadoDespliegue):
    decision = interrupt({
        "motivo": "aprobar nueva versión del prompt del asistente de proyectos",
        "huella_propuesta": estado["huella_nueva"],
    })
    return {"aprobado": decision is True}


def aplicar(estado: EstadoDespliegue):
    if estado["aprobado"]:
        print("Versión activada:", estado["huella_nueva"])
        return {"huella_activa": estado["huella_nueva"]}
    print("Versión rechazada; se mantiene:", estado["huella_activa"])
    return {}


grafo = StateGraph(EstadoDespliegue)
grafo.add_node("proponer", proponer)
grafo.add_node("supervisar", supervisar)
grafo.add_node("aplicar", aplicar)
grafo.add_edge(START, "proponer")
grafo.add_edge("proponer", "supervisar")
grafo.add_edge("supervisar", "aplicar")
grafo.add_edge("aplicar", END)
app_despliegue = grafo.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    entrada = {"huella_nueva": HUELLA_NUEVA, "huella_activa": HUELLA_ANTERIOR, "aprobado": False}
    # Dos escenarios independientes: aprobación y rechazo.
    print("IMPORTANTE: Se ejecutará dos veces para cubrir ambos caminos, responder s y luego n.")
    for numero in (1, 2):
        config = {"configurable": {"thread_id": f"despliegue-{numero}"}}
        resultado = app_despliegue.invoke(entrada.copy(), config=config)
        assert "__interrupt__" in resultado
        assert resultado["huella_activa"] == HUELLA_ANTERIOR
        snapshot = app_despliegue.get_state(config)
        print("Pendiente:", snapshot.interrupts[0].value)
        while True:
            decision = input("Aprobar la nueva versión? s/n: ").strip().lower()
            if decision in ("s", "n"):
                break
        aprobar = decision == "s"
        resultado = app_despliegue.invoke(Command(resume=aprobar), config=config)
        print("Estado final:", resultado)
        assert resultado["aprobado"] == aprobar
        assert resultado["huella_activa"] == (HUELLA_NUEVA if aprobar else HUELLA_ANTERIOR)
        assert not app_despliegue.get_state(config).next
