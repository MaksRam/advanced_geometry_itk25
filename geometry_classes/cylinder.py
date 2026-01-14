import math
from math import pi

class Cylinder:
    name = 'Tsilinder'
    fields = [('radius', 'Raadius'), ('height', 'Pikkus')]
    def __init__(self, radius, height):
        try:
            self.radius = float(radius)
            self.height = float(height)
        except ValueError:
            raise ValueError('Raadius ja kõrgus peavad olema numbrid!')

        if self.radius <= 0 or self.height <= 0:
            raise ValueError('Raadius ja kõrgus peavad olema positiivsed arvud')

    def volume(self):
        """Ruumala"""
        return pi * self.radius ** 2 * self.height

    def lateral_area(self):
        """Külgpindala"""
        return 2 * pi * self.radius * self.height

    def top_area(self):
        """Põhja pindala"""
        return pi * self.radius ** 2

    def total_area(self):
        """Ruumala"""
        return 2 * pi * self.radius * (self.radius + self.height)

    def __str__(self):
        return (f'Raadius: {self.radius}\n'
                f'Kõrgus: {self.height}\n'
                f'Ruumala: {self.volume()}\n'
                f'Külgpindala: {self.lateral_area()}\n'
                f'Põhja pindala: {self.top_area()}\n'
                f'Kogu pindala: {self.total_area()}\n'
                )

    def results(self) -> dict:
        """Ühtne väljund GUI jaoks"""
        return {'Raadius': self.radius,
                'Kõrgus': self.height,
                'Ruumala': self.volume(),
                'Põhja pindala': self.top_area(),
                'Kogu pindala': self.total_area(),
                }

class Rectangle:
    name = 'Ristkülik'
    fields = [('length', 'Pikkus'), ('width', 'Laius')]
    def __init__(self, length, width):
        try:
            self.width = int(width)
            self.length = int(length)
        except ValueError:
            print('Raadius ja kõrgus peavad olema täisarv!')

        if self.width <= 0 or self.length <= 0:
            raise ValueError('Raadius ja kõrgus peavad olema positiivsed arvud')

    def perimeter(self):
        return 2 * (self.width + self.length)

    def area(self):
        return self.width * self.length

    def diagonal(self):
        return math.sqrt(self.width**2 + self.length**2)

    def results(self) -> dict:
        """Ühtne väljund GUI jaoks"""
        return {
            'Pikkus': self.length,
            'Laius': self.width,
            'Ümbermõõt': self.perimeter(),
            'Pindala': self.area(),
            'Diagonaal': self.diagonal()
        }