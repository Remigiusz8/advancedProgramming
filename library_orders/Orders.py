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
