print("EJERCICIO 1: Básico")
# Imprime todos los números enteros del 0 al 100.
for i in range(0, 101):
    print(i)

print("\n" + "-" * 50)


print("EJERCICIO 2: Múltiples de 2")
# Imprime todos los números múltiplos de 2 entre 2 y 500.
for i in range(2, 501):
    if i % 2 == 0:
        print(i)

print("\n" + "-" * 50)

print("EJERCICIO 3: Contando Vanilla Ice")
# Del 1 al 100:
# Si divisible por 5 → "ice ice"
# Si divisible por 10 → "baby"
# Importante: divisible por 10 también es divisible por 5
# Por lo tanto, primero evaluamos el de 10
for i in range(1, 101):
    if i % 10 == 0:
        print("baby")
    elif i % 5 == 0:
        print("ice ice")
    else:
        print(i)

print("\n" + "-" * 50)


print("EJERCICIO 4: Wow. Número gigante a la vista")
# Suma de todos los pares entre 0 y 500,000
suma_pares = 0
for i in range(0, 500001, 2):  # saltamos de 2 en 2
    suma_pares += i

print(f"La suma total de todos los pares hasta 500,000 es: {suma_pares}")

print("\n" + "-" * 50)


print("EJERCICIO 5: Regrésame al 3")
# Desde 2024 hacia atrás, en pasos de 3
for i in range(2024, 0, -3):
    print(i)

print("\n" + "-" * 50)


print("EJERCICIO 6: Contador dinámico")

# Variables de ejemplo (puedes cambiarlas libremente):
numInicial = 3
numFinal = 10
multiplo = 2

print(f"Mostrando los múltiplos de {multiplo} entre {numInicial} y {numFinal}:")
for i in range(numInicial, numFinal + 1):
    if i % multiplo == 0:
        print(i)

print("\nFIN DEL PROGRAMA")
