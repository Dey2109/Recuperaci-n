# =====================================================================
# BUCLE DEL 0 AL 10
# =====================================================================
print("=== BUCLE DEL 0 AL 10 ===")
# range(0, 11) va desde el 0 hasta el 10 (el 11 es exclusivo)
for i in range(0, 11):
    print(f"Número: {i}")

print("\n" + "="*40 + "\n")

# =====================================================================
# TABLAS DE MULTIPLICAR DEL 0 AL 10
# =====================================================================
print("=== TABLAS DE MULTIPLICAR (0 al 10) ===")

# El primer bucle define qué tabla estamos calculando (del 0 al 10)
for tabla in range(0, 11):
    print(f"\n--- TABLA DEL {tabla} ---")
    
    # El segundo bucle multiplica esa tabla por los números del 0 al 10
    for i in range(0, 11):
        resultado = tabla * i
        print(f"{tabla} x {i} = {resultado}")