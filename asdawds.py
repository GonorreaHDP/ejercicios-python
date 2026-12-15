for c in range(1, 202):
    salida = ""
    if c % 3 == 0:
        salida += "pin"
    if c % 5 == 0:
        salida += "pon"
    print(salida or c)