productos = []

n = int(input("¿Cuántos productos desea registrar? "))

for i in range(n):
    print("\nProducto", i + 1)

    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))

    productos.append({
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    })

print("\nProductos con cantidad menor a 10")

for producto in productos:
    if producto["cantidad"] < 10:
        print("-------------------------")
        print("Nombre:", producto["nombre"])
        print("Precio:", producto["precio"])
        print("Cantidad:", producto["cantidad"])

total = 0

for producto in productos:
    total += producto["precio"] * producto["cantidad"]

print("\nValor total del inventario: $", round(total, 2))