# 1. Solicitar la edad
edad = int(input("Por favor, ingresa tu edad: "))

# 2. El filtro del portero con 3 salidas (if / elif / else)
if edad >= 18 and edad < 100:
    print("Bienvenido al club. ¡Disfruta la noche!")

elif edad < 18 and edad >= 0:
    print("Lo siento, regresa en unos años.")

else:
    # El 3cer mensaje: Por si intentan engañar al sistema
    print("Error: Edad no válida. Por favor, muestra una identificación real.")