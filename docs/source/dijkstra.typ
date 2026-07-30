#import "@preview/lovelace:0.3.1": *

= Algoritmo de Dijkstra
El algoritmo de Dijkstra es un célebre algoritmo para encontrar la ruta más corta entre dos nodos, o el arbol de distancia mínima desde un nodo, de un grafo ponderado positivo. Fue desarrollado por Edger Dijkstra en 1956.

El funcionamiento de Dijkstra, para la ruta entre dos nodos $s$ y $t$ se describe en el siguiente pseudocódigo. $Q$ es una *cola de prioridad* y $W$ es el peso de la arista dada. `backtrack` es un diccionario que registra el padre de cada nodo para poder armar el camino de regreso.

#pseudocode-list[
  + *dijkstra*($G$, $s$, $t$):
    + *para* $v in V$:
      + distancia[$v$] ← $oo$
      + backtrack[$v$] ← NIL
      + Q.enqueue($v$, $oo$)
    + distancia[$s$] ← 0
    + Q.update($s$, 0)
    + *mientras* Q no está vacío:
      + $u$ ← Q.dequeue()
      + *si* $u$ = $t$: *retornar* backtrack
      + *para* $(u, v) in G$:
        + $d$ ← distancia[$u$] + W($u$, $v$)
        + *si* $d$ < distancia[$v$]:
          + distancia[$v$] ← $d$
          + backtrack[$v$] ← u
          + Q.update($v$, $d$)
    + *retornar* backtrack
]

Luego se reconstruye el camino entre los nodos usando el `backtrack`:

#pseudocode-list[
  + *camino*(backtrack, $s$, $t$):
    + S ← []
    + $u$ ← $t$
    + *si* backtrack[$u$] $or u = s$:
      + *mientras* $u !=$ NIL:
        + S.push($u$)
        + u ← backtrack[$u$]
    + *retornar* S
]

Una cola de prioridad es un árbol binario que al insertar un elemento empieza a intercambiarlo con sus hijos para garantizar orden ascendente entre padres e hijos (min-heap). Así encontramos al menor elemento sacando el primero, y la cola actualiza las posiciones. Es más eficiente que ordenar o buscar en una lista cada vez. En Python están disponibles estas estructuras de datos por medio de la librería `heapq`.

== ¿Por que solo funciona en aristas positivas?
Dijkstra solo funciona en grafos de distancia positiva porque esto le da la garantía de que la distancia de un nodo no disminuye, sino que encuentra las rutas que son más cortas antes de descartar el nodo y seguir. Debido a que Dijkstra confía en que los costos de cada ruta a un nodo solo subirán después de visitar ese nodo, cuando una arista tiene peso negativo la regla se rompe y ahora una ruta nueva puede llegar con menos peso a un nodo ya visitado, lo cual genera rutas subóptimas.

Además las distancias negativas en un grafo pueden generar un bucle donde el algoritmo disminuye la distancia de los nodos que conforman ese bucle de forma infinita. Para resolver todos estos problemas existe el *algoritmo de Bellman-Ford*.

== Variante para prohibiciones
Si alguna arista o nodo está prohibido, hay una variante de Dijkstra en este repo que puede recibir ese nodo o arista y filtrarlo de las búsquedas, alterando el resultado efectivamente. No requere mayores cambios en la lógica del algoritmo: después de la asignación de $u$ en el bucle *mientras* verificamos que el nodo vecino, o la arista que nos conecta a él, no esté prohibida. Si lo está, se omite.
