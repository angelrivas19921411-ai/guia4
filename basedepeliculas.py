peliculas = []

n = int(input("¿Cuántas películas desea registrar? "))

for i in range(n):
    print("\nPelícula", i + 1)

    titulo = input("Título: ")
    genero = input("Género: ")
    anio = int(input("Año: "))

    cantidad = int(input("¿Cuántos actores desea agregar? "))

    actores = []

    for j in range(cantidad):
        actores.append(input(f"Actor {j + 1}: "))

    peliculas.append({
        "titulo": titulo,
        "genero": genero,
        "anio": anio,
        "actores": actores
    })

buscar = input("\nIngrese un género: ")

print("\nPelículas encontradas")

for pelicula in peliculas:
    if pelicula["genero"].lower() == buscar.lower():
        print(pelicula["titulo"])

antigua = peliculas[0]

for pelicula in peliculas:
    if pelicula["anio"] < antigua["anio"]:
        antigua = pelicula

print("\nPelícula más antigua:", antigua["titulo"])

print("\nCantidad de actores")

for pelicula in peliculas:
    print(pelicula["titulo"], "-", len(pelicula["actores"]))

titulos = []

for pelicula in peliculas:
    if pelicula["anio"] >= 2010:
        titulos.append(pelicula["titulo"])

print("\nPelículas del 2010 en adelante")

for titulo in titulos:
    print(titulo)