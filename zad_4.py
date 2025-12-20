def numbers_by_twos(numbers):
    numbers_list = []
    for number in range(len(numbers)):
        if number % 2 != 0:
            numbers_list.append(numbers[number])

    return numbers_list


random_numbers = [33, 6, 7, 886, 2, 0, 21, 55, 74, 2]
print(numbers_by_twos(random_numbers))
