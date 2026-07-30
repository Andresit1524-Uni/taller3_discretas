import heapq


def dijkstra(
    graph: dict[str, dict[str, float]], source: str, target: str
) -> tuple[float, list]:
    """
    Calcula la distancia mínima y el camino entre source y target usando el algoritmo de Dijkstra.

    Retorna la distancia total y el camino lista
    """

    if source not in graph or target not in graph:
        return float("inf"), []

    # Distancia mínima a cada nodo
    costs: dict[str, float] = {node: float("inf") for node in graph}
    # Padre de cada nodo
    backtrack: dict[str, str] = {node: None for node in graph}
    # Lista de nodos visitados
    visited: dict[str, bool] = {node: False for node in graph}

    costs[source] = 0.0

    # Cola de prioridad almacenando (nodo, distancia)
    pq = [(source, 0.0)]
    while pq:
        u, _ = heapq.heappop(pq)

        # Marca como visitado
        if visited[u]:
            continue
        visited[u] = True

        if u == target:
            break

        # Itera sobre los vecinos
        for v, peso in graph[u].items():
            if visited[v] or costs[v] <= costs[u] + peso:
                continue

            costs[v] = costs[u] + peso
            backtrack[v] = u
            heapq.heappush(pq, (v, costs[v]))

    # Reconstruir el camino desde target hasta source
    camino = []
    actual = target
    if costs[target] != float("inf"):
        while actual is not None:
            camino.append(actual)
            actual = backtrack[actual]
        camino.reverse()

    return costs[target], camino
