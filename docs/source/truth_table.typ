= Tablas de verdad y circuitos lógicos
Una tabla de verdad enumera, para todas las posibles combinaciones de valores de verdad de las variables de entrada, el resultado de evaluar una expresión lógica. Es una herramienta fundamental tanto para el álgebra booleana como para el diseño de circuitos digitales, donde cada expresión lógica corresponde a un circuito combinacional construido con compuertas.

== Generación de combinaciones
Para una expresión con $n$ variables, existen $2^n$ posibles combinaciones de valores de verdad. En este ejercicio se trabaja con hasta 4 variables ($P$, $Q$, $R$, $S$), por lo que el número de filas de la tabla es como máximo $2^4 = 16$. En vez de generar estas combinaciones manualmente, se aprovecha la función ```py itertools.product([True, False], repeat=4)``` de Python, que genera automáticamente el producto cartesiano de los valores de verdad para las 4 variables.

== Representación binaria
Aunque internamente los valores de verdad se manejan como los booleanos `True` y `False` de Python, en la tabla impresa se muestran como 1 y 0, que es la convención usada en circuitos digitales (1 para verdadero/alto, 0 para falso/bajo). Cada expresión lógica se recibe como una función de Python que toma los valores de $P$, $Q$, $R$ y $S$ y devuelve el resultado de evaluarla; por ejemplo, la expresión $(P and Q) or (not R)$ se implementa traduciendo directamente los conectores lógicos a los operadores `and`, `or` y `not` de Python.

== De la tabla al circuito
Cada fila de la tabla de verdad corresponde a una posible combinación de señales de entrada a un circuito lógico, y el resultado final es la señal de salida que produciría ese circuito para esa combinación. Por esto, generar la tabla de verdad de una expresión es equivalente a simular exhaustivamente el comportamiento de su circuito correspondiente para todas las entradas posibles, sin necesidad de construirlo físicamente.
