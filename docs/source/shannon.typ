= Entropía de la información de Shannon
No todos los mensajes tienen la misma información. Mientras otros son repetitivos y no dicen mucho, otros son más aleatorios, y esa "aleatoriedad" se puede medir. Gracias al trabajo de Claude Shannon, podemos medir la incertidumbre, también llamada *entropía* de un mensaje.

Los mensajes más repetitivos tienen más capacidades de ser comprimidos hacia mensajes equivalents de menor entropía por medio de una _codificación_ con la codificación Huffman.

Dado un mensaje en un alfabeto $chi$, la entropía de un mensaje $X$ es:

$
  H(X) = - sum_(x in chi) p_x log p_x
$

Donde $p_x$ es la probabilidad de encontrar $x$ en el mensaje $X$. Por supuesto los caracteres que no aparecen son de probabilidad 0, por lo que se pueden omitir de la suma:

$
  H(X) = - sum_(x in X) p_x log p_x
$

Lo más común es usar el logaritmo en base 2 (por la influencia del binario) por lo que nos queda:

$
  H(X) = - sum_(x in X) p_x log_2 p_x
$

Esta es la *entropía de Shannon* de un mensaje.

== ¿Por que difiere la información de la extensión?
La información depende de cuantas "cosas nuevas" cuenta el texto. Un texto extenso no cuenta nada si es repetitivo, mientras que uno aleatorio es más extraño y por ende, mas comunicativo.

Veamos un ejemplo. Si tenemos un mensaje con un solo caracter repetido, de longitud $n$ podemos calcular la entropía de ese único caracter, donde entonces $p_x = 1$ (porque el único caracter está en todo el mensaje):

$
  H(X) & = 1 dot cancel(log_2 1) \
  H(X) & = 0
$

Cero entropía. Cero información. Ahora con un mensaje donde cada caracter es diferente. La probabilidad ahora es de $1/n$ para cada uno:

$
  H(X) & = - sum_(i = 1)^n 1/n log_2 1/n \
  H(X) & = - sum_(i = 1)^n 1/n (cancel(log_2 1) - log_2 n) \
  H(X) & = sum_(i = 1)^n 1/n log_2 n \
  H(X) & = (log_2 n) / n sum_(i = 1)^n 1 \
  H(X) & = (log_2 n) / cancel(n) dot cancel(n) \
  H(X) & = log_2 n
$

Ahora obtenemos información directamente proporcional al logaritmo del tamaño del mensaje, siempre que no haya repetición. La entropía está por debajo de $log_2 n$. Entonces descubrimos que la entropía es acotada y siempre positiva:

$
  0 <= H(X) <= log_2 n
$

Nuestro uso de logaritmos base 2 hace que esta entropía este en _shannons_ o bits, un estándar común en teoría de información. También tenemos a la mano los _Nats_ ($ln$) y _Dits_ ($log_10$).
