def check_params(numbers: list, number: int) -> bool:
    if number in numbers:
        return True
    else:
        return False


numbers_list = [6, 2, 4, 5]
number = 4

print(check_params(numbers_list, number))
