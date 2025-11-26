print("--- Formulario de Registro ---")

nombre = input("Ingresa tu nombre: ")
ciudad = input("Ingresa tu ciudad: ")
edad = int(input("Ingresa tu edad: "))
estatura = float(input("Ingresa tu estatura en metros (ej: 1.65): "))
respuesta = input("¿Te gusta programar? (yes/no): ").lower()
le_gusta_programar = True if respuesta == "yes" else False

print("\n--- Resumen de tu información ---")
print(f"Nombre: {nombre}")
print(f"Ciudad: {ciudad}")
print(f"Edad: {edad}")
print(f"Estatura: {estatura} m")
print(f"¿Le gusta programar?: {le_gusta_programar}")

if le_gusta_programar:
    print("¡Genial! Sigue practicando Python 💻")
else:
    print("No hay problema, ¡quizás te guste después! 🌱")
