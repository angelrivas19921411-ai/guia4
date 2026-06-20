estudiantes = []

n = int(input("¿Cuántos estudiantes desea registrar? "))

for i in range(n):
    print("\nEstudiante", i + 1)

    nombre = input("Nombre: ")
    notas = []

    for j in range(4):
        nota = float(input(f"Nota {j + 1}: "))
        notas.append(nota)

    promedio = sum(notas) / 4

    estudiantes.append({
        "nombre": nombre,
        "notas": notas,
        "promedio": promedio
    })

mejor = estudiantes[0]
peor = estudiantes[0]
promedio_general = 0

print("\nPromedio de cada estudiante")

for estudiante in estudiantes:
    print(estudiante["nombre"], "->", round(estudiante["promedio"], 2))

    promedio_general += estudiante["promedio"]

    if estudiante["promedio"] > mejor["promedio"]:
        mejor = estudiante

    if estudiante["promedio"] < peor["promedio"]:
        peor = estudiante

print("\nMejor promedio")
print(mejor["nombre"], "-", round(mejor["promedio"], 2))

print("\nPeor promedio")
print(peor["nombre"], "-", round(peor["promedio"], 2))

print("\nEstudiantes aprobados")

for estudiante in estudiantes:
    if estudiante["promedio"] >= 70:
        print(estudiante["nombre"], "-", round(estudiante["promedio"], 2))

promedio_general = promedio_general / len(estudiantes)

print("\nPromedio general del curso:", round(promedio_general, 2))