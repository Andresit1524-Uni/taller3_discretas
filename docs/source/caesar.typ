= Cifrado César
El cifrado César es uno de los cifrados por sustitución más antiguos que existen, y consiste en desplazar cada letra del mensaje original un número fijo $k$ de posiciones dentro del alfabeto. Según cuenta la tradición, fue usado por Julio César para comunicarse con sus generales.

Tomando como referencia el código ASCII de cada letra, podemos representarla por su posición $x in {0, ..., 25}$ dentro del alfabeto. Cifrar un caracter con la llave $k$ corresponde entonces a la operación:

$
  E(x) = (x + k) mod 26
$

Y para descifrarlo, simplemente se invierte el desplazamiento:

$
  D(x) = (x - k) mod 26
$

El módulo 26 es justamente lo que nos permite "dar la vuelta" al alfabeto: si al sumar $k$ nos pasamos de la letra z, el resultado continúa desde la a nuevamente.

== Mayúsculas, minúsculas y otros caracteres
Como el código ASCII no numera las letras empezando en 0 (la 'a' minúscula es 97 y la 'A' mayúscula es 65), antes de aplicar la fórmula se le resta a cada letra el código ASCII de su respectiva base (97 para minúsculas, 65 para mayúsculas), obteniendo así su posición $x$ dentro del alfabeto. Luego de aplicar el desplazamiento, se le vuelve a sumar la base para regresar al rango de códigos ASCII de la letra cifrada. Cualquier caracter que no sea una letra (espacios, comas, números, etc.) se deja intacto, sin desplazarlo.

== Descifrado sin conocer la llave
Como solo existen 26 posibles valores para $k$ (de 0 a 25), es posible descifrar un mensaje sin conocer la llave usada para cifrarlo: basta con probar los 26 desplazamientos posibles y mostrárselos todos a quien esté descifrando, para que identifique cuál de ellos forma un mensaje con sentido. Esta *fuerza bruta* es precisamente lo que hace que el cifrado César sea considerado inseguro para uso real: su espacio de llaves es demasiado pequeño como para protegerlo de un ataque exhaustivo.
