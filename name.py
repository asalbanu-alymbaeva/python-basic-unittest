# SAMPLE FOR UNITTEST


# CLASS UNIT TEST SAMPLE
class Car:
    def __init__(self, make, model, year, km = 0, price = None):
        self.make = make
        self.model = model
        self.year = year
        self.__km = km
        self.price = price

    def set_price(self, price):
        self.price = price

    def add_km(self, km):
        if km >= 0:
            self.__km += km
        else:
            raise ValueError("km can not be negative")

    def get_info(self):
        info = f"{self.make.upper()} {self.model.upper()}: {self.year}"
        if self.__km > 0:
            info += f". Km: {self.__km}"
        if self.price:
            info += f". Price: {self.price}"
        return info

    def get_km(self):
        return self.__km


# FUNCTION UNIT TEST SAMPLE
def get_fullname(name, surname, middlename = ''):
    if middlename:
        return f"{name.title()} {middlename.title()} {surname.title()}"
    else:
        return f"{name.title()} {surname.title()}"


def get_area(r, pi = 3.1415):
    return pi * r**2

def get_perimeter(r, pi = 3.1415):
    return 2 * pi * r