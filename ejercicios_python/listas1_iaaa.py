numeros = []

while True:
    entrada = input("Introduce un número (o 'fin' para terminar): ").strip()
    if entrada.lower() == "fin":
        break
    try:
        numero = float(entrada)
        if numero.is_integer():
            numero = int(numero)
        numeros.append(numero)
    except ValueError:
        print("Entrada no válida. Escribe un número o 'fin'.")

if numeros:
    ascendente = sorted(numeros)
    descendente = sorted(numeros, reverse=True)
    print("Lista original:", numeros)
    print("Menor a mayor:", ascendente)
    print("Mayor a menor:", descendente)
else:
    print("No se introdujeron números.")