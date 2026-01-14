from math import sqrt

class Cuboid:
    name = 'Risttahukas'
    fields = [('length', 'Pikkus'), ('width', 'Laius'), ('height', 'Kõrgus')]

    def __init__(self, length, width, height):
        try:
            self.length = float(length)
        except ValueError:
            raise ValueError('Pikkus peab olema number.')

        try:
            self.width = float(width)
        except ValueError:
            raise ValueError('Laius peab olema number.')

        try:
            self.height = float(height)
        except ValueError:
            raise ValueError('Kõrgus peab olema number.')

        if self.length <= 0:
            raise ValueError('Pikkus peab olema positiivne arv.')
        if self.width <= 0:
            raise ValueError('Laius peab olema positiivne arv.')
        if self.height <= 0:
            raise ValueError('Kõrgus peab olema positiivne arv.')

    def area(self):
        return 2 * ((self.length * self.width) + (self.length * self.height) + (self.width * self.height))

    def volume(self):
        return self.length * self.width * self.height

    def diagonal(self):
        return sqrt(self.length**2 + self.width**2 + self.height**2)

    def __str__(self):
        return (f'Pikkus: {self.length}\n'
                f'Laius:  {self.width}\n'
                f'Kõrgus: {self.height}\n'
                f'Pindala:   {self.area()}\n'
                f'Diagonaal: {self.diagonal()}\n'
                f'Ruumala:   {self.volume()}\n')

    def results(self) -> dict:
        """Ühtne väljund GUI jaoks"""
        # key: value results
        return {
            'Pikkus': self.length,
            'Laius': self.width,
            'Kõrgus': self.height,
            'Pindala': self.area(),
            'Diagonaal': self.diagonal(),
            'Ruumala': self.volume(),
        }