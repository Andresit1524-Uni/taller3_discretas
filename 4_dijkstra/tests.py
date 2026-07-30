from graph import TM_BOGOTA
from main import dijkstra


def test_dijkstra():
    # Test 1: Usme a Universidades
    dist, camino = dijkstra(TM_BOGOTA, "Usme", "Universidades")
    assert round(dist, 2) == 21.34
    assert camino == ["Usme", "Calle 72", "Universidades"]

    # Test 2: Suba a Norte
    dist, camino = dijkstra(TM_BOGOTA, "Suba", "Norte")
    assert round(dist, 2) == 5.42
    assert camino == ["Suba", "Norte"]

    # Test 3: Mismo origen y destino
    dist, camino = dijkstra(TM_BOGOTA, "UNAL", "UNAL")
    assert dist == 0
    assert camino == ["UNAL"]

    print("¡Todos los tests pasaron exitosamente!")


if __name__ == "__main__":
    test_dijkstra()
