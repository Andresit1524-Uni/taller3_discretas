import heapq
from math import inf


def dijkstra(
    graph: dict[str, dict[str, float]],
    source: str,
    target: str,
    forbidden: str | tuple[str, str] | None = None,
) -> tuple[float, list]:
    """
    Calcula la distancia mínima y el camino entre source y target usando el algoritmo de Dijkstra.
    Tiene en cuenta si algun nodo o arista está prohibido/cerrado.

    Retorna la distancia total y el camino
    """

    if source not in graph or target not in graph:
        return inf, []

    if isinstance(forbidden, str) and (source == forbidden or target == forbidden):
        return inf, []

    # Distancia mínima a cada nodo
    costs: dict[str, float] = {node: inf for node in graph}
    # Padre de cada nodo
    backtrack: dict[str, str | None] = {node: None for node in graph}
    # Lista de nodos visitados
    visited: dict[str, bool] = {node: False for node in graph}

    costs[source] = 0.0

    # Cola de prioridad almacenando (distancia, nodo)
    pq = [(0.0, source)]
    while pq:
        _, u = heapq.heappop(pq)

        # Marca como visitado
        if visited[u]:
            continue
        visited[u] = True

        if u == target:
            break

        # Itera sobre los vecinos
        for v, peso in graph[u].items():
            if visited[v]:
                continue

            # Prohibido nodo
            if isinstance(forbidden, str) and v == forbidden:
                continue

            # Prohibido arista (en cualquier sentido para grafo no dirigido)
            if isinstance(forbidden, tuple):
                if (u == forbidden[0] and v == forbidden[1]) or (
                    u == forbidden[1] and v == forbidden[0]
                ):
                    continue

            if costs[v] > costs[u] + peso:
                costs[v] = costs[u] + peso
                backtrack[v] = u
                heapq.heappush(pq, (costs[v], v))

    # Reconstruir el camino desde target hasta source
    camino = []
    actual = target
    if costs[target] != inf:
        while actual is not None:
            camino.append(actual)
            actual = backtrack[actual]
        camino.reverse()

    return costs[target], camino
