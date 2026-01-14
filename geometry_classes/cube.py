from math import sqrt
class Cube:
    name = 'Kuup'
    fields = [('side', 'Külg')]

    def __init__(self, side):
        try:
            self.side = float(side)
        except ValueError:
            raise ValueError('Külg peab olema number.')

        if self.side <= 0:
            raise ValueError('Külje pikkus peab olema positiivne arv.')

    def face_diagonal(self):
        """Külje diagonaal"""
        return self.side * sqrt(2)

    def solid_diagonal(self):
        """Vastas nurkade diagonaal"""
        return self.side * sqrt(3)

    def volume(self):
        """Ruumala"""
        return self.side ** 3

    def area(self):
        """Pindala (polnud vaja)"""
        return 6 * self.side ** 2

    def __str__(self):
        return (f'Külg:    {self.side}\n'
                f'Ruumala: {self.volume()}\n'
                f'Pindala: {self.area()}\n'
                f'Külje diagonaal:         {self.face_diagonal()}\n'
                f'Vastasnurkade diagonaal: {self.solid_diagonal()}\n')

    def results(self) -> dict:
        """Ühtne väljund GUI jaoks"""
        # TODO key: value results
        return {'Külg': self.side,
                'Ruumala': self.volume(),
                'Pindala': self.area(),
                'Külje diagonaal': self.face_diagonal(),
                'Vastasnurkade diagonaal': self.solid_diagonal(),
                  }