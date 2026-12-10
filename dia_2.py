with open ("input.txt", "r") as f:
    programa = f.read().strip()

colores = "roygbv"
posicion = 0
distancia_total = 0

for instruccion in programa:
    destino = colores.index(instruccion)

    if destino > posicion:
        distancia = destino - posicion

    else:
        distancia = 6 - posicion + destino

    distancia_total += distancia
    posicion = destino

print("En el orden normal, ha recorrido:", distancia_total)

contador = {}

for color in programa:
    if color in contador:
        contador[color] += 1

    else:
        contador[color] = 1

posicion = 0
distancia_total = 0

while sum(contador.values()) > 0:

    mejor_color = ""
    mejor_distancia = -1

    for color in contador:
        if contador[color] > 0:
            destino = colores.index(color)

            if destino > posicion:
                distancia = destino - posicion

            else:
                distancia = 6 - posicion + destino

            if distancia > mejor_distancia:
                mejor_distancia = distancia
                mejor_color = color

    distancia_total += mejor_distancia
    posicion = colores.index(mejor_color)
    contador[mejor_color] -= 1

print("Distancia maxima:", distancia_total)
