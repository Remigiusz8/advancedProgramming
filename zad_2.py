def multiply_by_2(random_numbers):
    numbers_multiplied = []

    for number in random_numbers:
        number *= 2
        numbers_multiplied.append(number)

    return numbers_multiplied


def multiply_by_2_optimized(random_numbers):
    return [i * 2 for i in random_numbers]


numbers_list = [2, 7, 4, 13, 5]
print(multiply_by_2(numbers_list))
print(multiply_by_2_optimized(numbers_list))
