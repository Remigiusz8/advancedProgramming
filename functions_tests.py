import functions


def test_palindrom(value, result):
    assert functions.is_palindrome(value) == result


test_palindrom("kajak", True)
test_palindrom("Kobyła ma mały bok", True)
test_palindrom("python", False)
test_palindrom("", True)
test_palindrom("A", True)

def test_fibonacci(number, result):
    assert functions.fibonacci(number) == result


test_fibonacci(0, 0)
test_fibonacci(1, 1)
test_fibonacci(5, 5)
test_fibonacci(10, 55)
test_fibonacci(-1, None)


def test_vowels(text, result):
    assert functions.count_vowels(text) == result


test_vowels("Python", 2)
test_vowels("AEIOUY", 6)
test_vowels("bcd", 0)
test_vowels("", 0)
test_vowels("Próba żółwia", 3)

def test_discount(price, discount, result):
    assert functions.calculate_discount(price, discount) == result


test_discount(100, 0.2, 80.0)
test_discount(50, 0, 50.0)
test_discount(200, 1, 0.0)
# test_discount(100, -0.1, None)
# test_discount(100, 1.5, None)

def test_flatten(nest_list, result):
    assert functions.flatten_list(nest_list) == result


test_flatten([1, 2, 3], [1, 2, 3])
test_flatten([1, [2, 3], [4, [5]]], [1, 2, 3, 4, 5])
test_flatten([], [])
test_flatten([[[1]]], [1])
test_flatten([1, [2, [3, [4]]]], [1, 2, 3, 4])

def test_frequencies(word, result):
    assert functions.word_frequencies(word) == result


test_frequencies("To be or not to be", {"to": 2, "be": 2, "or": 1, "not": 1})
test_frequencies("Hello, hello!", {"hello": 2})
test_frequencies("", {})
test_frequencies("Python Python python", {"python": 3})
test_frequencies("Ala ma kota, a kot ma Ale.", {'ala': 1, 'ma': 2, 'kota': 1, 'a': 7, 'kot': 2, 'ale': 1})

def test_prime(number, result):
    assert functions.is_prime(number) == result

test_prime(2, True)
test_prime(3, True)
test_prime(4, False)
test_prime(0, False)
test_prime(1, False)
test_prime(5, True)
test_discount(97, True)
