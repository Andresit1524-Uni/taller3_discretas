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
    total_chars = len(raw)

    if total_chars == 0:
        return probabilities

    for char, f in frecuencies.items():
        probabilities[char] = f / total_chars

    return probabilities


def shannon_entropy(raw: str) -> float:
    """Calcula la entropía de Shannon de un texto"""

    if not raw:
        return 0.0

    entropy_sum: float = 0.0
    p: dict = probability(raw)

    for p_i in p.values():
        if p_i > 0:
            entropy_sum -= p_i * log2(p_i)

    return entropy_sum


def compare_messages(msg1, msg2) -> int:
    """Compara la entropía de dos textos y arroja el resultado como un entero.

    1: mayor el primero
    0: iguales
    -1: mayor el segundo
    """

    h1 = shannon_entropy(msg1)
    h2 = shannon_entropy(msg2)

    # Comparación y retorno
    if abs(h1 - h2) < 1e-9:
        return 0

    return 1 if h1 > h2 else -1
