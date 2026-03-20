# contar múltiplos de 7 y 9 entree 1000 y 5000

contador7 = 0
contador9 = 0

for numero in range(1000, 5001):
    if numero % 7 == 0:
        contador7 += 1
    if numero % 9 == 0:
        contador9 += 1

print("cantidad de multiplos de 7:", contador7)
print("cantidad de multiplos de 9:", contador9)