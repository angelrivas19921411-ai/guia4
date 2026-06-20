productos = {}

n = int(input("¿Cuántos productos desea registrar? "))

for i in range(n):
    print("\nProducto", i + 1)

    nombre = input("Nombre: ")

    precios = []

    for j in range(4):
        precio = float(input(f"Precio {j + 1}: "))
        precios.append(precio)

    productos[nombre] = tuple(precios)

print("\nInformación de los productos")

for nombre, precios in productos.items():
    mayor = max(precios)
    menor = min(precios)
    promedio = sum(precios) / len(precios)

    print("\nProducto:", nombre)
    print("Precio más alto:", mayor)
    print("Precio más bajo:", menor)
    print("Promedio:", round(promedio, 2))

    if precios[-1] > precios[0]:
        print("El precio subió.")
    elif precios[-1] < precios[0]:
        print("El precio bajó.")
    else:
        print("El precio no cambió.")

print("\nProductos con promedio mayor a 500")

for nombre, precios in productos.items():
    promedio = sum(precios) / len(precios)

    if promedio > 500:
        print(nombre, "-", round(promedio, 2))