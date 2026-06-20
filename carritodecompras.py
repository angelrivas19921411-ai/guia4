carrito = []

n = int(input("¿Cuántos productos desea agregar? "))

for i in range(n):
    print("\nProducto", i + 1)

    nombre = input("Nombre: ")
    precio = float(input("Precio unitario: "))
    cantidad = int(input("Cantidad: "))

    carrito.append({
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    })

total = 0

for producto in carrito:
    subtotal = producto["precio"] * producto["cantidad"]
    producto["subtotal"] = subtotal
    total += subtotal

if total > 50:
    descuento = total * 0.15
else:
    descuento = 0

pagar = total - descuento

carrito.sort(key=lambda x: x["precio"], reverse=True)

print("\n========= TICKET =========")

for producto in carrito:
    print("Producto:", producto["nombre"])
    print("Precio:", producto["precio"])
    print("Cantidad:", producto["cantidad"])
    print("Subtotal:", round(producto["subtotal"], 2))
    print("---------------------------")

print("Total:", round(total, 2))
print("Descuento:", round(descuento, 2))
print("Total a pagar:", round(pagar, 2))