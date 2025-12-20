class Property:
    def __init__(self, area, rooms: int, price, address):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address

    def __str__(self):
        return f"""
Obiekt {self.__class__.__name__}
Area: {self.area}
Rooms: {self.rooms}
Price: {self.price}
Address: {self.address}"""


class House(Property):
    def __init__(self, area, rooms, price, address, plot: int):
        super().__init__(area, rooms, price, address)
        self.plot = plot

    def __str__(self):
        return f"""
{super().__str__()}
Plot: {self.plot}"""


class Flat(Property):
    def __init__(self, area, rooms, price, address, floor):
        super().__init__(area, rooms, price, address)
        self.floor = floor

    def __str__(self):
        return f"""
{super().__str__()}
Floor: {self.floor}"""
    
h = House(70.22, 5, 123211.00, "23 Governor Rd", 80)
f = Flat(50.05, 3, 100000.50, "Workers estate 1b/22", 4)

print(h)
print(f)