def generate_list_trios(list_a, list_b, list_c):
    result_list = []  # O(1)

    for element_a in list_a:  # O(n)
        for element_b in list_b:  # O(n * m)
            for element_c in list_c:  # O(n * m * k)
                result_list.append(f'{element_a} {element_b} {element_c}')

    return result_list  # O(1)


# Complejidad temporal: O(n * m * k)
# Tenemos tres ciclos for anidados.
# Por cada elemento de list_a, recorremos list_b y por cada elemento de list_b, recorremos list_c.
# Si las tres listas tienen el mismo tamaño, la complejidad seria O(n³).