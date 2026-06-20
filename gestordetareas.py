tareas = []

n = int(input("¿Cuántas tareas desea ingresar? "))

for i in range(n):
    print("\nTarea", i + 1)

    descripcion = input("Descripción: ")
    prioridad = input("Prioridad (alta/media/baja): ")
    estado = input("Estado (pendiente/completada): ")

    tareas.append((i + 1, descripcion, prioridad, estado))

print("\nTareas pendientes")

orden = {"alta": 1, "media": 2, "baja": 3}

pendientes = []

for tarea in tareas:
    if tarea[3].lower() == "pendiente":
        pendientes.append(tarea)

pendientes.sort(key=lambda x: orden[x[2].lower()])

for tarea in pendientes:
    print(tarea)

buscar = int(input("\nIngrese el ID que desea completar: "))

nuevas = []

for tarea in tareas:
    if tarea[0] == buscar:
        nuevas.append((tarea[0], tarea[1], tarea[2], "completada"))
    else:
        nuevas.append(tarea)

tareas = nuevas

completadas = 0

for tarea in tareas:
    if tarea[3].lower() == "completada":
        completadas += 1

porcentaje = (completadas / len(tareas)) * 100

print("Porcentaje completado:", round(porcentaje, 2), "%")