votos = []

n = int(input("¿Cuántos votos desea registrar? "))

for i in range(n):
    print("\nVoto", i + 1)

    candidato = input("Nombre del candidato: ")
    mesa = input("Número de mesa: ")

    votos.append({
        "candidato": candidato,
        "mesa": mesa
    })

conteo = {}

for voto in votos:
    nombre = voto["candidato"]

    if nombre in conteo:
        conteo[nombre] += 1
    else:
        conteo[nombre] = 1

print("\nResultados")

for candidato, cantidad in conteo.items():
    porcentaje = (cantidad / len(votos)) * 100
    print(candidato)
    print("Votos:", cantidad)
    print("Porcentaje:", round(porcentaje, 2), "%")
    print()

ganador = max(conteo, key=conteo.get)

print("Ganador:", ganador)

print("\nVotos duplicados")

duplicado = False

for i in range(len(votos)):
    for j in range(i + 1, len(votos)):
        if votos[i]["candidato"] == votos[j]["candidato"] and votos[i]["mesa"] == votos[j]["mesa"]:
            print(votos[i])
            duplicado = True

if not duplicado:
    print("No se encontraron votos duplicados.")