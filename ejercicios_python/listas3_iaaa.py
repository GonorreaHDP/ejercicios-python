lista = [4, 2, 7, 4, 9, 4, 1]
buscado_str = input(f"Lista actual: {lista}\n¿Qué número quieres buscar?: ").strip()

try:
    buscado = int(buscado_str)
except ValueError:
    buscado = buscado_str

indices = [i for i, elemento in enumerate(lista) if elemento == buscado]
total = len(indices)

print(f"El elemento {buscado!r} aparece {total} vez/veces.")
if indices:
    print("Índices donde aparece:", indices)
else:
    print("No está en la lista.")