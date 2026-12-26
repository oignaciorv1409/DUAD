def bubble_sort(numbers):
    for iteration in range(len(numbers) - 1):
        for index in range(len(numbers) - 1):
            current_number = numbers[index]
            next_number = numbers[index + 1]

            if current_number > next_number:
                numbers[index] = next_number
                numbers[index + 1] = current_number


my_numbers = [9, 5, 3, 8, 1, 4, 7, 2, 6]

print("Lista original:")
print(my_numbers)

bubble_sort(my_numbers)

print("Lista ordenada:")
print(my_numbers)