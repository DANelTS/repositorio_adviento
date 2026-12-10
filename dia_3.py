with open("input.txt", "r") as f:
    mapa = [linea.strip() for linea in f]

filas = len(mapa)
columnas = len(mapa[0])

arboles = set()

for fila in range(filas):
    for columna in range(columnas):
        if mapa[fila][columna] == "#":
            arboles.add((fila, columna))


# PARTE 1
cuadrados_parte1 = 0

for fila in range(filas):
    for columna in range(columnas):

        if mapa[fila][columna] == "#":

            lado = 1

            while fila + lado < filas and columna + lado < columnas:

                if (
                    mapa[fila][columna + lado] == "#"
                    and mapa[fila + lado][columna] == "#"
                    and mapa[fila + lado][columna + lado] == "#"
                ):
                    cuadrados_parte1 += 1

                lado += 1


# PARTE 2
cuadrados = set()

lista_arboles = list(arboles)

for i in range(len(lista_arboles)):
    x1, y1 = lista_arboles[i]

    for j in range(i + 1, len(lista_arboles)):
        x2, y2 = lista_arboles[j]

        dx = x2 - x1
        dy = y2 - y1

        # Rotación 90º
        x3 = x2 - dy
        y3 = y2 + dx

        x4 = x1 - dy
        y4 = y1 + dx

        if (x3, y3) in arboles and (x4, y4) in arboles:
            cuadrado = tuple(sorted([
                (x1, y1),
                (x2, y2),
                (x3, y3),
                (x4, y4)
            ]))
            cuadrados.add(cuadrado)

        # Rotación -90º
        x3 = x2 + dy
        y3 = y2 - dx

        x4 = x1 + dy
        y4 = y1 - dx

        if (x3, y3) in arboles and (x4, y4) in arboles:
            cuadrado = tuple(sorted([
                (x1, y1),
                (x2, y2),
                (x3, y3),
                (x4, y4)
            ]))
            cuadrados.add(cuadrado)

cuadrados_parte2 = len(cuadrados)

print("Parte 1:", cuadrados_parte1)
print("Parte 2:", cuadrados_parte2)