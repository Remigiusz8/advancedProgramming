def check_if_even(number: int) -> bool:
    if number % 2 == 0:
        return True
    else:
        return False
    
checked_number = check_if_even(4)

if checked_number:
    print('Liczba parzysta')
else:
    print('Liczba nieparzysta')