import math
from math import pi

class Cylinder:
    name = 'Tsilinder'
    fields = [('side', 'Külg')]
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

class Rectangle:
    name = 'HJHjkhfhjds'
    fields = [('side', 'Külfdsdfsg')]
    def __init__(self, laius, pikkus):
        try:
            self.laius = int(laius)
            self.pikkus = int(pikkus)
        except ValueError:
            print('Raadius ja kõrgus peavad olema täisarv!')

        if self.laius <= 0 or self.pikkus <= 0:
            raise ValueError('Raadius ja kõrgus peavad olema positiivsed arvud')

    def perimeter(self):
        return 2 * (self.laius + self.pikkus)

    def area(self):
        return self.laius * self.pikkus

    def diagonal(self):
        return math.sqrt(self.laius**2 + self.pikkus**2)