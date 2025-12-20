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
