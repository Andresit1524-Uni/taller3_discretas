= Computación multipartita segura (MPC)
La computación multipartita segura (o *MPC*, por sus siglas en inglés) permite que varias partes calculen conjuntamente un resultado (como una suma o un promedio) sobre datos privados, sin que ninguna de ellas necesite revelar su valor individual a las demás. En este ejercicio se implementa un esquema básico de *reparto de secretos* aditivo, usado para calcular el promedio de un conjunto de notas sin que ningún servidor llegue a conocer la nota individual de un estudiante.

== Reparto aditivo de un secreto
La idea central es que cualquier número $i$ se puede "romper" en varias partes (llamadas *shares*) que, sumadas bajo un módulo $M$ determinado, reconstruyen el valor original, pero que individualmente no revelan ninguna información sobre $i$. Para repartir una nota $i$ entre 3 servidores, se generan dos números aleatorios $s_1$ y $s_2$ entre 0 y $M - 1$, y se calcula el tercero como:

$
  s_3 = (i - s_1 - s_2) mod M
$

De esta forma, sumando los tres shares y aplicando de nuevo el módulo, se recupera exactamente la nota original:

$
  (s_1 + s_2 + s_3) mod M = i
$

Cada servidor recibe únicamente uno de los tres valores $s_1$, $s_2$ o $s_3$, que por sí solo es indistinguible de un número aleatorio: sin conocer los otros dos shares, es imposible reconstruir $i$ a partir de uno solo.

== Sumando sin revelar
Como la suma es una operación *homomórfica* respecto a este reparto aditivo, cada servidor puede sumar de forma independiente todos los shares que recibió de las distintas notas, sin necesidad de comunicarse con los otros servidores durante este paso:

$
  "suma"_j = (sum_i s_(i, j)) mod M
$

Solo al final, cuando se combinan las tres sumas parciales $"suma"_1$, $"suma"_2$ y $"suma"_3$ (aplicando de nuevo el módulo $M$), se obtiene la suma total de todas las notas, y a partir de ella el promedio del curso. En ningún momento del proceso se ha revelado una nota individual a ningún servidor.

== Sobre el módulo
El módulo $M$ debe ser lo suficientemente grande para que la suma total de las notas quepa dentro de él sin generar un desbordamiento indeseado (aunque el desbordamiento controlado, vía el módulo, es justamente el mecanismo que oculta la información de cada share). Adicionalmente, en este ejercicio se restringe cada nota individual al rango $[0, 50]$, siguiendo el rango típico de calificación de la universidad.
