# adicão e subtração:
from fractions import Fraction

v1 = Fraction(3, 5)
v2 = Fraction(6, 5)
v3 = Fraction(12, 5)
v_teste = v1 + v2 - v3
print(v_teste)

# denominadores diferentes:
a1 = Fraction(2, 5)
a2 = Fraction(5, 3)
a3 = Fraction(11, 6)
a_teste = a1 + a2 - a3
print(a_teste)

# multiplicação
b1 = Fraction(4, 5)
b2 = Fraction(10, 3)
b3 = Fraction(7, 12)
b_teste = b1 * b2 * b3
print(b_teste)

# divisão de fração
c1 = Fraction(8, 3)
c2 = Fraction(6, 5)
c_teste = c1 / c2
print(c_teste)

# ex final
x1 = Fraction(2, 3)
x2 = Fraction(4, 5)
x3 = Fraction(15, 8)
x4 = Fraction(4, 9)
x5 = Fraction(2, 3)
x_teste = 3 * ((((x1 - x2) * x3) + x4 / x5))
print(x_teste)