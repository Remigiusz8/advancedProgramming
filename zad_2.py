class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        average = sum(self.marks) / len(self.marks)
        if average > 50:
            return True
        else:
            return False

    def __str__(self):
        return f"Klasa {self.__class__.__name__}"


class Library:
    def __init__(self, city, street, zip_code, open_hours: str, phone):
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.open_hours = open_hours
        self.phone = phone

    def __str__(self):
        return f"Klasa {self.__class__.__name__}"


class Employee:
    def __init__(self, first_name, last_name,
                 hire_date, birth_date, city,
                 street, zip_code, phone):
        self.first_name = first_name
        self.last_name = last_name
        self.hire_date = hire_date
        self.birth_date = birth_date
        self.city = city
        self.street = street
        self.zip_code = zip_code
        self.phone = phone

    def __str__(self):
        return f"Klasa {self.__class__.__name__}"


class Book:
    def __init__(self, library, publication_date,
                 author_name, author_surname,
                 number_of_pages):
        self.library = library
        self.publication_date = publication_date
        self.author_name = author_name
        self.author_surname = author_surname
        self.number_of_pages = number_of_pages

    def __str__(self):
        return (f"Obiekt {self.library.__class__.__name__}\n"
                f"w klasie {self.__class__.__name__}")


class Order:
    def __init__(self, employee, student, books: list, order_date):
        self.employee = employee
        self.student = student
        self.books = books
        self.order_date = order_date

    def __str__(self):
        return (f"Obiekty {self.employee.__class__.__name__},\n"
                f"{self.student.__class__.__name__},\n"
                f"{self.books[0].__class__.__name__}\n"
                f"w klasie {self.__class__.__name__}")


l1 = Library("Katowice", "Nowa", "44-322", "from 5 to 10", 123123123)
l2 = Library("Kraków", "Mariacka", "22-222", "from 10 to 12", 644644644)

b1 = Book(l1, "01-02-2002", "Anna", "Czarna", 32)
b2 = Book(l2, "23-12-1999", "Mariusz", "Kowalski", 600)
b3 = Book(l1, "02-03-2004", "Adrian", "Wójcik", 654)
b4 = Book(l2, "20-10-2013", "Joanna", "Markiewicz", 501)
b5 = Book(l1, "11-11-2011", "Michał", "Czuba", 54)

p1 = Employee("Jan", "Kowal", "12-12-2000",
              "10-06-1980", "Łódź", "Słoneczna",
              "33-321", 111111111)
p2 = Employee("Tomasz", "Łapa", "12-04-2025",
              "01-07-2001", "Opole", "Środkowa",
              "65-262", 777777777)
p3 = Employee("Jacek", "Marsz", "09-08-2019",
              "17-09-1997", "Gdańsk", "Sopocka",
              "98-999", 555555555)

s1 = Student("Andrzej", [45, 76, 86])
s2 = Student("Dorota", [56, 54, 53])

o1 = Order(p2, s1, [b1, b2, b4], "14-11-2025")
o2 = Order(p3, s2, [b2, b3], "12-12-2024")

print(o1)
print(o2)
