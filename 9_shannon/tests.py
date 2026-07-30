from main import compare_messages, frecuency, probability, shannon_entropy


def test_frecuency():
    f = frecuency("hello")
    assert f == {"h": 1, "e": 1, "l": 2, "o": 1}


def test_probability():
    p = probability("hello")
    assert p["h"] == 0.2
    assert p["e"] == 0.2
    assert p["l"] == 0.4
    assert p["o"] == 0.2


def test_shannon_entropy():
    # Mensaje uniforme (4 caracteres de igual prob -> log2(4) = 2.0 bits)
    assert round(shannon_entropy("abcd"), 4) == 2.0
    # Mensaje de un solo carácter repetido -> 0 bits
    assert shannon_entropy("aaaa") == 0.0
    # Cadena vacía -> 0.0
    assert shannon_entropy("") == 0.0


def test_compare_messages():
    # "abcd" (entropía 2.0) vs "aaaa" (entropía 0.0) -> 1
    assert compare_messages("abcd", "aaaa") == 1
    # "aaaa" vs "abcd" -> -1
    assert compare_messages("aaaa", "abcd") == -1
    # "abcd" vs "dcba" -> 0 (igual entropía)
    assert compare_messages("abcd", "dcba") == 0


if __name__ == "__main__":
    test_frecuency()
    test_probability()
    test_shannon_entropy()
    test_compare_messages()
    print("¡Todos los tests de 9_shannon pasaron exitosamente!")
