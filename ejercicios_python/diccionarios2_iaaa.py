notas = {
    "Ana": 8.5,
    "Luis": 4.0,
    "Marta": 9.2,
    "Carlos": 3.5,
    "Lucía": 6.0,
}

if notas:
    media = sum(notas.values()) / len(notas)
    mejor_alumno = max(notas, key=notas.get)
    mejor_nota = notas[mejor_alumno]
    suspendidos = [alumno for alumno, nota in notas.items() if nota < 5]

    print(f"Nota media: {media:.2f}")
    print(f"Mejor nota: {mejor_alumno} ({mejor_nota})")
    if suspendidos:
        print("Han suspendido (< 5):", ", ".join(suspendidos))
    else:
        print("Nadie ha suspendido.")
else:
    print("No hay notas registradas.")