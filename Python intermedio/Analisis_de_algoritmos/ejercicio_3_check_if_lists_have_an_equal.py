def check_if_lists_have_an_equal(list_a, list_b):
    for element_a in list_a:  # O(n)
        for element_b in list_b:  # O(n * m)
            if element_a == element_b:  # O(1)
                return True  # O(1)

    return False  # O(1)


# Complejidad temporal: O(n * m)
# Esto se debe a que por cada elemento de list_a, podemos recorrer todos los elementos de list_b.
# Si ambas listas tienen el mismo tamaño, la complejidad seria O(n²).