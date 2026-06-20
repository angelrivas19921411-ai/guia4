temperaturas = []

n = int(input("¿Cuántos días desea registrar? "))

for i in range(n):
    print("\nDía", i + 1)

    dia = input("Nombre del día: ")
    maxima = float(input("Temperatura máxima: "))
    minima = float(input("Temperatura mínima: "))

    temperaturas.append((dia, maxima, minima))

suma = 0

for dato in temperaturas:
    suma += (dato[1] + dato[2]) / 2

promedio = suma / len(temperaturas)

mas_caliente = temperaturas[0]
mas_frio = temperaturas[0]

for dato in temperaturas:
    if dato[1] > mas_caliente[1]:
        mas_caliente = dato

    if dato[2] < mas_frio[2]:
        mas_frio = dato

print("\nPromedio de temperaturas:", round(promedio, 2))
print("Día más caliente:", mas_caliente[0])
print("Día más frío:", mas_frio[0])

print("\nDías con diferencia mayor a 10 grados")

for dato in temperaturas:
    if dato[1] - dato[2] > 10:
        print(dato[0], "-", dato[1] - dato[2], "grados")