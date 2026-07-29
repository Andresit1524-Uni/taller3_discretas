from math import log2


def frecuency(raw: str) -> dict:
    """Calcula la frecuencia de cada caracter en un mensaje.

    Retorna un diccionario caracter -> frecuencia
    """

    chars: dict = {}
    for char in raw:
        if char not in chars:
            chars[char] = 1
            continue

        chars[char] += 1

    return chars


def probability(raw: str) -> dict:
    """Calcula la probabilidad de obtener cada caracter en un texto

    Retorna un diccionario caracter -> probabilidad
    """

    probabilities: dict = {}
    frecuencies: dict = frecuency(raw)

    for char, f in frecuencies.items():
        probabilities[char] = 1 / f

    return probabilities


def shannon_entropy(raw: str) -> float:
    """Calcula la entropía de Shannon de un texto"""

    sum: float = 0
    p: dict = probability(raw)

    for p_i in p.values():
        sum += p_i * log2(p_i)

    return sum


def compare_messages(msg1, msg2) -> int:
    """Compara la entropía de dos textos y arroja el resultado como un entero.

    1: mayor el primero
    0: iguales
    -1: mayor el segundo
    """

    h1 = shannon_entropy(msg1)
    h2 = shannon_entropy(msg2)

    # Comparación y retorno
    if h1 == h2:
        return 0

    return 1 if h1 > h2 else -1
