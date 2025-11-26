print("--- Generador de Tablas de Multiplicar ---")

continuar = 'yes'

while continuar.lower() == "yes":
    try:
        numero = int(input("Ingresa un número para generar su tabla: "))

        print(f"\nTabla de multiplicar del {numero}:")

        for i in range(1, 13):
            resultado = numero * i
            print(f"{numero} x {i} = {resultado}")

        print("\n¿Quieres generar otra tabla?")
        continuar = input("Escribe 'yes' para continuar o cualquier otra tecla para salir: ")
        print()

    except ValueError:
        print("Error: Debes ingresar un número entero.\n")