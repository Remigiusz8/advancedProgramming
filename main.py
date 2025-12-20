from library_orders.Students import Student
from library_orders.Books import Book
from library_orders.Libraries import Library
from library_orders.Employees import Employee
from library_orders.Orders import Order


if __name__ == "__main__":
    l1 = Library("Katowice", "Nowa", "44-322", "from 5 to 10", 123123123)
    l2 = Library("Kraków", "Mariacka", "22-222", "from 10 to 12", 644644644)

    b1 = Book(l1, "01-02-2002", "Anna", "Czarna", 32)
    b2 = Book(l2, "23-12-1999", "Mariusz", "Kowalski", 600)
    b3 = Book(l1, "02-03-2004", "Adrian", "Wójcik", 654)
    b4 = Book(l2, "20-10-2013", "Joanna", "Markiewicz", 501)
    b5 = Book(l1, "11-11-2011", "Michał", "Czuba", 54)

    p1 = Employee(
        "Jan", "Kowal", "12-12-2000",
        "10-06-1980", "Łódź", "Słoneczna",
        "33-321", 111111111)
    p2 = Employee(
        "Tomasz", "Łapa", "12-04-2025",
        "01-07-2001", "Opole", "Środkowa",
        "65-262", 777777777)
    p3 = Employee(
        "Jacek", "Marsz", "09-08-2019",
        "17-09-1997", "Gdańsk", "Sopocka",
        "98-999", 555555555)

    s1 = Student("Andrzej", [45, 76, 86])
    s2 = Student("Dorota", [56, 54, 53])

    o1 = Order(p2, s1, [b1, b2, b4], "14-11-2025")
    o2 = Order(p3, s2, [b2, b3], "12-12-2024")

    print(o1)
    print(o2)
