def convertir_temperatura():
    print("\n--- Conversor de Temperatura ---")
    print("1. Celsius a Fahrenheit")
    print("2. Fahrenheit a Celsius")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        cel= float(input("Ingresa temperatura en °C: "))
        far = (cel * 9/5) + 32
        print(f"{cel} °C equivalen a {far:.2f} °F\n\n") #formateo 2 decimales

    elif opcion == "2":
        far = float(input("Ingresa temperatura en °F: "))
        cel = (far - 32) * 5/9
        print(f"{far} °F equivalen a {cel:.2f} °C\n\n") #formateo 2 dec

    else:
        print("Opción inválida.\n\n")
        
def convertir_monedas():
    print("\n--- Conversor de Monedas ---")
    print("1. USD a CLP")
    print("2. CLP a USD")

    opcion = input("Selecciona una opción: ")

    # Tipo de cambio fijo para fines educativss
    tasa = 950

    if opcion == "1":
        usd = float(input("Ingresa monto en USD: "))
        clp = usd * tasa
        print(f"{usd} USD equivalen a {clp:.2f} CLP\n\n")

    elif opcion == "2":
        clp = float(input("Ingresa monto en CLP: "))
        usd = clp / tasa
        print(f"{clp} CLP equivalen a {usd:.2f} USD\n\n")

    else:
        print("Opción inválida.\n\n")

def convertir_longitud():
    print("\n--- Conversor de Longitudes ---")
    print("1. Metros a Kilómetros")
    print("2. Kilómetros a Metros")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        m = float(input("Ingresa metros: "))
        km = m / 1000
        print(f"{m} m equivalen a {km:.3f} km\n\n")

    elif opcion == "2":
        km = float(input("Ingresa kilómetros: "))
        m = km * 1000
        print(f"{km} km equivalen a {m:.0f} m\n\n")

    else:
        print("Opción inválida.\n\n")

# MENÚ PRINCIPAL
print("--- Conversor Multifuncional ---")

while True:
    print("1. Convertir temperatura")
    print("2. Convertir monedas")
    print("3. Convertir longitudes")
    print("4. Salir")
    
    option=input( "\n Elige una opción:\n")
    
    match option:
        
        case "4":
            print("Saliendo del programa...")
            break
        case "1":
            convertir_temperatura();
        case "2":
            convertir_monedas();
        case "3":
            convertir_longitud();
        case _:
            print("❌ Opción no válida.\n")
        