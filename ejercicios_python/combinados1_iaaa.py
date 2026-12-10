nombres = []

for i in range(5):
    nombre = input(f"Introduce el nombre {i + 1}: ").strip()
    nombres.append(nombre)

longitudes = {}
for nombre in nombres:
    longitudes[nombre] = len(nombre.replace(" ", ""))

print("\nLista de nombres:", nombres)
print("Diccionario (nombre -> nº de letras):", longitudes)