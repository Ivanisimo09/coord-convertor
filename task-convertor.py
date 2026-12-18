import math

class CoordConverter:

    def to_polar(self, x, y):
        r = math.sqrt(x**2 + y**2)
        phi = math.atan2(y, x)
        return r, phi

    def to_x_y(self, r, phi):
        x = r * math.cos(phi)
        y = r * math.sin(phi)
        return x, y

convert = CoordConverter()


x = int(input('Введите X: '))
y = int(input('Введите Y: '))
print(f"Полярные координаты:{convert.to_polar(x,y)}")


r = int(input('Введите R: '))
phi = float(input('Введите φ(phi): '))
print(f"Декартовые координаты:{convert.to_x_y(r,phi)}")