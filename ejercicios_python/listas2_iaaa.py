numeros = [10, 3, 7, 8, 14, 5, 22, 9]
pares = []
impares = []

for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print("Lista original:", numeros)
print("Pares:", pares)
print("Impares:", impares)