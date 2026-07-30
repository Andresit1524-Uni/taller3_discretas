from math import inf

from graph import TM_BOGOTA
from main import dijkstra


def test_dijkstra_no_forbidden():
    # Ruta normal de Usme a Universidades
    dist, camino = dijkstra(TM_BOGOTA, "Usme", "Universidades")
    assert round(dist, 2) == 21.34
    assert camino == ["Usme", "Calle 72", "Universidades"]


def test_dijkstra_forbidden_node():
    # Bloquear "Calle 72" (el camino normal pasa por ahí)
    _, camino = dijkstra(TM_BOGOTA, "Usme", "Universidades", forbidden="Calle 72")
    # Debería desviarse por Usme -> UNAL -> Américas/Norte -> Universidades
    assert "Calle 72" not in camino
    assert camino[0] == "Usme" and camino[-1] == "Universidades"


def test_dijkstra_forbidden_edge():
    # Bloquear la arista ("Calle 72", "Universidades")
    _, camino = dijkstra(
        TM_BOGOTA, "Usme", "Universidades", forbidden=("Calle 72", "Universidades")
    )
    assert ("Calle 72", "Universidades") not in zip(camino[:-1], camino[1:])
    assert ("Universidades", "Calle 72") not in zip(camino[:-1], camino[1:])


def test_dijkstra_source_forbidden():
    # Si la estación origen está cerrada
    dist, camino = dijkstra(TM_BOGOTA, "Usme", "Universidades", forbidden="Usme")
    assert dist == inf
    assert camino == []


if __name__ == "__main__":
    test_dijkstra_no_forbidden()
    test_dijkstra_forbidden_node()
    test_dijkstra_forbidden_edge()
    test_dijkstra_source_forbidden()
    print("¡Todos los tests de 5_dijkstra_if_closed pasaron exitosamente!")
