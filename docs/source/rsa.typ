#import "@preview/lovelace:0.3.1": *

= RSA de juguete
RSA es un algoritmo de cifrado asimétrico: usa una *llave pública* para cifrar y una *llave privada*, distinta, para descifrar. Esta implementación es una versión "de juguete", en la que se trabaja con números pequeños para poder observar el algoritmo sin la sobrecarga computacional necesaria para asegurar RSA en un caso real (donde se usan números primos gigantescos).

== Generación de llaves
Para generar las llaves, se escogen dos números primos $p$ y $q$, y se calcula:

$
  n = p q
$

$n$ es el módulo bajo el cual se realizan todas las operaciones, y hace parte tanto de la llave pública como de la privada. Luego se calcula la función indicatriz de Euler $phi(n)$:

$
  phi(n) = (p-1)(q-1)
$

Se escoge un exponente $e$ coprimo con $phi(n)$, formando así la llave pública $(n, e)$. La llave privada $d$ es el *inverso modular* de $e$ módulo $phi(n)$, es decir, el número que cumple:

$
  e d equiv 1 quad (mod phi(n))
$

== Cálculo del inverso modular
Para hallar $d$ usamos el *algoritmo extendido de Euclides*, que además de calcular el máximo común divisor entre $e$ y $phi(n)$, encuentra los coeficientes de la identidad de Bézout que lo expresan como combinación lineal de ambos números. Cuando $e$ y $phi(n)$ son coprimos, ese máximo común divisor es 1, y el coeficiente asociado a $e$ es justamente su inverso modular.

#pseudocode-list[
  + *inverso_modular*($e$, $phi_n$):
    + $m_0$ ← $phi_n$
    + $r_0$ ← 0
    + $r_1$ ← 1
    + *mientras* $e > 1$:
      + *si* $phi_n = 0$: *retornar* NIL
      + $q$ ← $e$ div $phi_n$
      + $e$ ← $phi_n$
      + $phi_n$ ← $e mod phi_n$
      + $r_0$ ← $r_1 - q dot r_0$
      + $r_1$ ← $r_0$
    + *si* $r_1 < 0$:
      + $r_1$ ← $r_1 + m_0$
    + *retornar* $r_1$
]

Si en algún punto $phi_n$ llega a 0 antes de que $e$ llegue a 1, significa que el máximo común divisor entre el $e$ y el $phi_n$ originales es mayor a 1, así que no existe inverso modular y no es posible generar una llave privada válida con esos valores.

== Cifrado y descifrado
Con las llaves ya calculadas, cifrar un mensaje $m$ (representado como un número menor a $n$) es tan sencillo como:

$
  c = m^e mod n
$

Y para descifrarlo, se usa la llave privada $d$ de forma análoga:

$
  m = c^d mod n
$

Esto funciona porque, gracias al pequeño teorema de Fermat y a que $e d equiv 1 space (mod phi(n))$, elevar el mensaje primero a la $e$ y luego a la $d$ nos devuelve al mensaje original módulo $n$.

== ¿Por qué es seguro (en teoría)?
La seguridad de RSA descansa en que, aunque $n$ es público, factorizarlo para recuperar $p$ y $q$ (y con ellos $phi(n)$ y la llave privada $d$) es computacionalmente muy costoso cuando $p$ y $q$ son primos suficientemente grandes. En esta versión de juguete usamos primos pequeños a propósito, precisamente para que el ejercicio sea manejable a mano, pero esto también significa que un $n$ tan pequeño sí se podría factorizar fácilmente y romper el cifrado.
