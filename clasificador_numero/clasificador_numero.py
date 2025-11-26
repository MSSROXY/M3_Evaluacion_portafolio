print("--- Clasificador de Números ---")

entrada = (input("Ingresa un número: "))

try:
    numero = float(entrada)
    if numero > 0:
        print(f"El número {numero} es POSITIVO.")
    elif numero < 0:
        print(f"El número {numero} es NEGATIVO.")
    else:
        print("El número es CERO.")

except ValueError:
    print("Error: Debes ingresar un número válido. No se permiten letras.")