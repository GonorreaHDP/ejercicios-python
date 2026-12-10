agenda = {}

while True:
    print("\n--- AGENDA DE CONTACTOS ---")
    print("1. Añadir contacto")
    print("2. Buscar contacto")
    print("3. Borrar contacto")
    print("4. Listar contactos")
    print("5. Salir")

    opcion = input("Elige una opción (1-5): ").strip()

    if opcion == "1":
        nombre = input("Nombre: ").strip().title()
        telefono = input("Teléfono: ").strip()
        if nombre and telefono:
            agenda[nombre] = telefono
            print(f"Contacto '{nombre}' guardado.")
        else:
            print("Nombre y teléfono no pueden estar vacíos.")

    elif opcion == "2":
        nombre = input("Nombre a buscar: ").strip().title()
        if nombre in agenda:
            print(f"{nombre}: {agenda[nombre]}")
        else:
            print(f"No se encontró a '{nombre}'.")

    elif opcion == "3":
        nombre = input("Nombre a borrar: ").strip().title()
        if nombre in agenda:
            del agenda[nombre]
            print(f"Contacto '{nombre}' eliminado.")
        else:
            print(f"No se encontró a '{nombre}'.")

    elif opcion == "4":
        if not agenda:
            print("La agenda está vacía.")
        else:
            print("\nContactos guardados:")
            for nombre, telefono in agenda.items():
                print(f"- {nombre}: {telefono}")

    elif opcion == "5":
        print("Saliendo de la agenda...")
        break

    else:
        print("Opción no válida. Elige entre 1 y 5.")