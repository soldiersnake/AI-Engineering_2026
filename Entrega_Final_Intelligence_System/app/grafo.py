"""El grafo de agentes (LangGraph). El supervisor está en el centro y delega.

    START → supervisor ─┬→ investigador ──→ supervisor
                        ├→ analista ─┬────→ supervisor
                        │            └→ aprobacion (si es crítico) → supervisor
                        ├→ redactor ──→ supervisor
                        └→ END
"""

from langgraph.graph import END, START, StateGraph

from app.agentes import EstadoGrafo, analista, aprobacion, investigador, redactor, supervisor


def despues_del_analista(estado: EstadoGrafo) -> str:
    """Human-in-the-loop solo cuando la criticidad es alta."""
    return "aprobacion" if estado["analisis"]["nivel_de_criticidad"] == "alta" else "supervisor"


def construir_grafo(checkpointer):
    g = StateGraph(EstadoGrafo)
    g.add_node("supervisor", supervisor)
    g.add_node("investigador", investigador)
    g.add_node("analista", analista)
    g.add_node("aprobacion", aprobacion)
    g.add_node("redactor", redactor)

    g.add_edge(START, "supervisor")
    # El supervisor elige a quién sigue (lo que puso en estado["siguiente"])
    g.add_conditional_edges("supervisor", lambda e: e["siguiente"], {
        "investigador": "investigador", "analista": "analista", "redactor": "redactor", "FIN": END,
    })
    g.add_edge("investigador", "supervisor")
    g.add_conditional_edges("analista", despues_del_analista, {"aprobacion": "aprobacion", "supervisor": "supervisor"})
    g.add_edge("aprobacion", "supervisor")
    g.add_edge("redactor", "supervisor")

    # El checkpointer guarda el estado después de cada paso: permite pausar (HITL) y sobrevivir reinicios
    return g.compile(checkpointer=checkpointer)
