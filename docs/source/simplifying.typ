#import "@preview/lovelace:0.3.1": *

= Simplificación booleana (Quine-McCluskey)
Una misma función booleana puede escribirse de muchas formas equivalentes, algunas mucho más largas que otras. El algoritmo de *Quine-McCluskey* permite simplificar una expresión booleana, expresada como una suma de minterminos, a una forma mínima (o cercana a la mínima) de suma de productos, reduciendo así la cantidad de compuertas necesarias para implementar el circuito correspondiente.

== Minterminos y representación binaria
Un mintérmino es un producto (AND) que involucra todas las variables de la función, cada una en su forma verdadera o negada, y que es verdadero para exactamente una combinación de entradas. Numerando esa combinación como un número binario (donde el bit $i$ indica si la variable $i$ está en forma verdadera o negada), cada mintérmino puede representarse simplemente como un número decimal entre 0 y $2^n - 1$, siendo $n$ el número de variables. Por ejemplo, para 3 variables $A$, $B$, $C$, el mintérmino 5 corresponde a la cadena binaria `101`, es decir, $A and (not B) and C$.

== Combinación de términos
La idea central del algoritmo es que dos minterminos que difieren en un único bit se pueden combinar en un solo término, reemplazando ese bit por un guion (`-`), que indica que esa variable ya no importa para ese término (fue "eliminada" por el proceso de simplificación). Por ejemplo, los minterminos `101` y `100` difieren solo en el último bit, por lo que se combinan en `10-`, equivalente a $A and (not B)$.

Este proceso se repite iterativamente: en cada nivel se agrupan los términos que se puedan combinar con el nivel anterior, y aquellos términos que ya no se puedan combinar con ningún otro se marcan como *implicantes primos*, y hacen parte del resultado final.

#pseudocode-list[
  + *simplificar*(minterminos, $n$):
    + actuales ← minterminos convertidos a binario
    + implicantes_primos ← ∅
    + *mientras* haya combinaciones posibles:
      + siguiente_nivel ← ∅, agrupados ← ∅
      + *para* cada par ($t_1$, $t_2$) en actuales:
        + *si* $t_1$ y $t_2$ difieren en un solo bit:
          + agregar la combinación a siguiente_nivel
          + marcar $t_1$ y $t_2$ como agrupados
      + implicantes_primos ← implicantes_primos ∪ (actuales − agrupados)
      + *si* siguiente_nivel está vacío: *retornar* implicantes_primos
      + actuales ← siguiente_nivel
]

== De implicantes primos a suma de productos
Una vez obtenidos los implicantes primos, cada uno se traduce a un término de la expresión final: cada bit en 1 corresponde a la variable en su forma verdadera, cada bit en 0 a su forma negada, y cada guion simplemente omite esa variable del término. Uniendo todos los términos con el operador OR (∨) se obtiene la expresión simplificada en *forma de suma de productos* (SOP, por sus siglas en inglés).

== Verificación de equivalencia
Como el proceso de agrupar bits podría, en principio, generar una expresión que no fuera realmente equivalente a la original, es importante verificar el resultado. Para esto, se evalúan tanto la expresión original (a partir de sus minterminos) como la expresión simplificada (a partir de sus implicantes primos) para todas las posibles combinaciones de entrada, y se comprueba que ambas produzcan siempre el mismo resultado.
