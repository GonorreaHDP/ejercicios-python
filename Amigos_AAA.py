LIMITE = 1000000


def divisores(num):
    lista = []
    for x in range(1, num):
        if num % x == 0:
            lista.append(x)
    return lista


def amigos(a, b):
    if sum(divisores(a)) == b and sum(divisores(b)) == a:
        return True
    else:
        return False


# Suma de divisores propios para cada número de 0 a LIMITE (rápido para 1.000.000)
suma_div = [0] * (LIMITE + 1)
for divisor in range(1, LIMITE // 2 + 1):
    for multiplo in range(divisor * 2, LIMITE + 1, divisor):
        suma_div[multiplo] += divisor

parejas_amigas = []
for a in range(1, LIMITE + 1):
    b = suma_div[a]
    if a < b <= LIMITE and suma_div[b] == a:
        parejas_amigas.append((a, b))