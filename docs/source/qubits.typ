= Qubits
Los Qubits (o Cúbits en español) son la mínima unidad de información para la computación cuántica, y análogos a los bits digitales.

Matemáticamente, un Qubit se representa con un vector unitario de componentes complejas, que representa cuan virado se encuentra entre el cero cuántico $|0 chevron.r$ y el 1 cuántico $|1 chevron.r$:

$
  |psi chevron.r = alpha|0 chevron.r + beta|1 chevron.r \
  |alpha|^2 + |beta|^2 = 1
$

== Compuertas lógicas
Las compuertas lógicas en la computación binaria, a diferencia de la computación tradicional, se logran con matrices. Las principales compuertas cuánticas son:

+ La compuerta de _Hadamard_, representada con $H$:

  $ H = 1/sqrt(2) mat(1, 1; 1, -1) $

+ La compuerta de Pauli-X o simplemente $X$. Equivale a una puerta NOT en computación clásica:

  $ X = mat(0, 1; 1, 0) $

+ La compuerta de Pauli-Z o simplemente $Z$. Intercambia el signo del componente $|1 chevron.r$ pero no el del $|0 chevron.r$:

  $ Z = mat(1, 0; 0, -1) $

Para evaluar la compuerta, primero armamos el vector:

$
  |psi chevron.r = vec(alpha, beta)
$

Y multiplicamos por la matriz de la compuerta. Como todas las compuertas son matrices unitarias, el resultado sigue normalizado y es un qubit válido.

== En que se diferencia de la computación real
Estas son simulaciones numéricas para un qubit. ¿Pero cómo se comporta un qubit real?.

Los qubit virtuales como los que simulamos usan algebra lineal para simular el estado del sistema cuántico, y luego por medio de generadores aleatorios se simula el colapso de función de onda que obliga al qubit a adquirir un estado fijo. Sin embargo, rápidamente la memoria para almacenar más qubits exige vectores de tamaño $2^n$, donde $n$ es la cantidad de qubits. Antes de los 100, ya es imposible procesarlos en una computadora clásica.

Por otro lado, los qubits se almacenan como hardware real de la computadora cuántica, y los fenómenos aleatorios y de superposición suceden de manera natural a su escala cuántica. Como resultado los cálculos son más fieles al mecanismo, pero aún pecan de ser muy frágiles, lentos y poco prácticos para pocos qubits.
