def only_even(numbers):
    even_numbers = []
    for number in range(len(numbers)):
        if numbers[number] % 2 == 0:
            even_numbers.append(numbers[number])

    return even_numbers


random_numbers = [123, 2, 67, 8, 4, 99, 434, 5, 8, 0]
print(only_even(random_numbers))
