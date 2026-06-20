agenda = {}

n = int(input("¿Cuántos contactos desea agregar? "))

for i in range(n):
    print("\nContacto", i + 1)

    nombre = input("Nombre: ")
    telefono = input("Teléfono: ")
    email = input("Email: ")
    ciudad = input("Ciudad: ")

    agenda[nombre] = {
        "telefono": telefono,
        "email": email,
        "ciudad": ciudad
    }

buscar = input("\nIngrese una ciudad para buscar contactos: ")

print("\nContactos encontrados:")

encontrado = False

for nombre, datos in agenda.items():
    if datos["ciudad"].lower() == buscar.lower():
        print("-----------------------")
        print("Nombre:", nombre)
        print("Teléfono:", datos["telefono"])
        print("Email:", datos["email"])
        encontrado = True

if not encontrado:
    print("No hay contactos en esa ciudad.")

nombre_largo = ""

for nombre in agenda:
    if len(nombre) > len(nombre_largo):
        nombre_largo = nombre

print("\nContacto con el nombre más largo:", nombre_largo)

eliminar = input("\nIngrese el nombre que desea eliminar: ")

if eliminar in agenda:
    del agenda[eliminar]
    print("Contacto eliminado.")
else:
    print("Ese contacto no existe.")

print("\nAgenda actual:")

for nombre, datos in agenda.items():
    print(nombre, "-", datos)