def is_palindrome(text: str) -> bool:
    text = text.lower().strip().replace(" ", "")
    if text == text[::-1]:
        return True
    else:
        return False
    

def fibonacci(n: int) -> int:
    if n < 0:
        return None
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
    

def count_vowels(text: str) -> int:
    vowels = ['a', 'e', 'i', 'o', 'u', 'y']
    counter = 0
    text = text.lower()
    for letter in text:
        if letter in vowels:
            counter += 1
    return counter


def calculate_discount(price: float, discount: float) -> float:
    if discount < 0 or discount > 1:
        raise ValueError("The discount value is out of range [0;1].")
    else:
        return price * (1 - discount)


def flatten_list(nested_list: list) -> list:
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def word_frequencies(text: str) -> dict:
    dictionary = {}
    text = text.lower()
    words = text.split(" ")
    for word in words:
        for letter in word:
            if not letter.isalnum():
                word = word.replace(letter, "")
        dictionary.update({word: text.count(word)})
    return dictionary


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    total_divisors = 2
    
    for i in range (2, int(n/2)+1): 
        if n % i == 0:
            total_divisors += 1
    if total_divisors == 2:
        return True
    else:
        return False
