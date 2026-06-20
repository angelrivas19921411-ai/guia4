ventas = {}

n = int(input("¿Cuántos meses desea registrar? "))

for i in range(n):
    print("\nMes", i + 1)

    mes = input("Nombre del mes: ")

    cantidad = int(input("¿Cuántas ventas registrará? "))

    lista = []

    for j in range(cantidad):
        venta = float(input(f"Venta {j + 1}: "))
        lista.append(venta)

    ventas[mes] = lista

print("\nResumen")

totales = {}

for mes, lista in ventas.items():
    total = sum(lista)
    promedio = total / len(lista)

    totales[mes] = total

    print(mes)
    print("Total:", round(total, 2))
    print("Promedio:", round(promedio, 2))
    print()

mayor = max(totales, key=totales.get)
menor = min(totales, key=totales.get)

print("Mes con más ventas:", mayor)
print("Mes con menos ventas:", menor)

meses = list(ventas.keys())

print("\nCrecimiento entre meses")

for i in range(len(meses) - 1):
    actual = sum(ventas[meses[i]])
    siguiente = sum(ventas[meses[i + 1]])

    if actual != 0:
        porcentaje = ((siguiente - actual) / actual) * 100
        print(meses[i], "->", meses[i + 1], ":", round(porcentaje, 2), "%")