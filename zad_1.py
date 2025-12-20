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
        

s1 = Student("Marek", [67,40,55,60])
print('S1: ', s1.is_passed())

s2 = Student("Natalia", [33,60,40,33])
print('S2: ', s2.is_passed())