# Agenda de Contactos usando Diccionarios

agenda = {}

def mostrar_menu():
    print("\n--- Agenda de Contactos ---")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Mostrar todos los contactos")
    print("4. Eliminar contacto")
    print("5. Salir")

while True:
    mostrar_menu()
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        nombre = input("Nombre del contacto: ").strip()
        telefono = input("Número telefónico: ").strip()
        correo = input("Correo electrónico: ").strip()

        agenda[nombre] = {
            "telefono": telefono,
            "correo": correo
        }
        print(f"Contacto '{nombre}' agregado con éxito.")

    elif opcion == "2":
        nombre = input("Nombre del contacto a buscar: ").strip()
        if nombre in agenda:
            print(f"\n📌 Información de {nombre}:")
            print(f"Teléfono: {agenda[nombre]['telefono']}")
            print(f"Correo: {agenda[nombre]['correo']}")
        else:
            print(f"El contacto '{nombre}' no existe en la agenda.")

    elif opcion == "3":
        if not agenda:
            print("\nLa agenda está vacía.")
        else:
            print("\n--- Lista de contactos ---")
            for nombre, datos in agenda.items():
                print(f"\n📌 {nombre}")
                print(f"Teléfono: {datos['telefono']}")
                print(f"Correo: {datos['correo']}")

    elif opcion == "4":
        nombre = input("Nombre del contacto a eliminar: ").strip()
        if nombre in agenda:
            del agenda[nombre]
            print(f"Contacto '{nombre}' eliminado.")
        else:
            print("Ese contacto no existe.")

    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida. Intenta nuevamente.")
