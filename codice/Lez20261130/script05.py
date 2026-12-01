# Operatori aritmetici
# • + somma: 5 + 2 = 7.
# • - sottrazione: 5 - 2 = 3.
# • * moltiplicazione: 5 * 2 = 10.
# • / divisione: 5 / 2 = 2.5 (restituisce float).
# • // divisione intera: 7 // 3 = 2.
# • % resto/modulo: 7 % 3 = 1.
# • ** potenza: 2 ** 3 = 8.

import math

a: int = 5
b: int = 2
quadrato_a: int = a ** 2

print("Somma:", a + b)
print("Sottrazione:", a - b)
print("Moltiplicazione:", a * b)
print("Divisione:", a / b)
print("Divisione intera:", a // b)
print("Resto:", a % b)
print("Potenza:", a ** b)
print("Quadrato di a:", quadrato_a)

print("Radice quadrata di a:", math.sqrt(a))

print(help(math))