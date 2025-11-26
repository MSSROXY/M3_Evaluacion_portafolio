import math

def area_cuadrado(lado):
    return lado * lado

def area_rectangulo(base, altura):
    return base * altura

def area_triangulo(base, altura):
    return (base * altura) / 2

def area_circulo(radio):
    return math.pi * (radio ** 2)

def mostrar_menu():
    print("\n--- Calculadora de Áreas ---")
    print("1. Área de un cuadrado")
    print("2. Área de un rectángulo")
    print("3. Área de un triángulo")
    print("4. Área de un círculo")
    print("5. Salir")

def ejecutar_programa():
    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-5): ")

        if opcion == "1":
            lado = float(input("Ingresa el lado del cuadrado: "))
            print(f"Área del cuadrado: {area_cuadrado(lado):.2f}")

        elif opcion == "2":
            base = float(input("Ingresa la base del rectángulo: "))
            altura = float(input("Ingresa la altura: "))
            print(f"Área del rectángulo: {area_rectangulo(base, altura):.2f}")

        elif opcion == "3":
            base = float(input("Ingresa la base del triángulo: "))
            altura = float(input("Ingresa la altura: "))
            print(f"Área del triángulo: {area_triangulo(base, altura):.2f}")

        elif opcion == "4":
            radio = float(input("Ingresa el radio del círculo: "))
            print(f"Área del círculo: {area_circulo(radio):.2f}")

        elif opcion == "5":
            print("¡Gracias por usar la calculadora!")
            break

        else:
            print("Opción inválida. Intenta nuevamente.")

ejecutar_programa()