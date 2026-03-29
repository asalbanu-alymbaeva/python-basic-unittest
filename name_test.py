import unittest
from name import get_fullname, get_area, get_perimeter, Car

# CLASS UNITTEST

class CarTest(unittest.TestCase):
    def setUp(self):
        make = "GM"
        model = "malibu"
        year = 2025
        self.price = 30000
        self.km = 10000
        self.avto1 = Car(make, model, year)
        self.avto2 = Car(make, model, year, price=self.price)

    def test_create(self):
        self.assertIsNotNone(self.avto1.make)
        self.assertIsNotNone(self.avto1.model)
        self.assertIsNotNone(self.avto1.year)

        self.assertIsNone(self.avto1.price)

        self.assertEqual(0, self.avto1.get_km())
        self.assertEqual(self.price, self.avto2.price)

    def test_set_price(self):
        new_price = 45000
        self.avto2.set_price(new_price)
        self.assertEqual(new_price, self.avto2.price)

    def test_add_km(self):
        self.avto1.add_km(self.km)
        self.assertEqual(self.km, self.avto1.get_km())

        new_km = -5000
        try:
            self.avto1.add_km(new_km)
        except ValueError as error:
            self.assertEqual(type(error), ValueError)


# FUNCTION UNITTEST
class NameTest(unittest.TestCase):
    def test_get_fullname(self):
        name = get_fullname("alijon", "valiyev")
        self.assertEqual(name, "Alijon Valiyev")

    def test_get_middlename(self):
        name = get_fullname("alijon", "valiyev", "olimovich")
        self.assertEqual(name, "Alijon Olimovich Valiyev")

class CircleTest(unittest.TestCase):
    def test_get_area(self):
        self.assertAlmostEqual(get_area(5), 78.54, 2)

    def test_get_perimeter(self):
        self.assertAlmostEqual(get_perimeter(5), 31.42, 2)


unittest.main()
