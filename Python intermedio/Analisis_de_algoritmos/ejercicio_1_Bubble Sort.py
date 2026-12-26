def bubble_sort(numbers):
    for iteration in range(len(numbers) - 1):  # O(n)
        for index in range(len(numbers) - 1):  # O(n²)
            current_number = numbers[index]  # O(1)
            next_number = numbers[index + 1]  # O(1)

            if current_number > next_number:  # O(1)
                numbers[index] = next_number  # O(1)
                numbers[index + 1] = current_number  # O(1)


my_numbers = [9, 5, 3, 8, 1, 4, 7, 2, 6]

bubble_sort(my_numbers)
print(my_numbers)

# Complejidad temporal: O(n²)
# Esto se debe a que tenemos dos ciclos for anidados.
# Por cada iteracion del primer for, se ejecuta el segundo for.