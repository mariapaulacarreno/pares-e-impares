# leer 20 numeros y encontar pares e impares

cant-pares = 0
cant-impares = 0

for i in range (1,21):
    n = int(input("Digite el numero" + str(i)+":"))
    m= n % 2
    if m == 0:
        cant_pares= cant_pares= +1
    else:
        cant_impares= cant_impares= +1

# output
print("cantidad de pares:", cant_pares)
print("cantidad de impares:", cant_impares)
