# Dia 6: Obscured Airfield - ambas partes sin importar modulos.


def distancias(inicio, conexiones):
    dist = {inicio: 0}
    cola = [inicio]
    indice = 0

    while indice < len(cola):
        actual = cola[indice]
        indice += 1

        for vecino in conexiones[actual]:
            if vecino not in dist:
                dist[vecino] = dist[actual] + 1
                cola.append(vecino)

    return dist


def orientar(x, y, opcion):
    if opcion == 0:
        return x, y
    elif opcion == 1:
        return x, -y
    elif opcion == 2:
        return -x, y
    elif opcion == 3:
        return -x, -y
    elif opcion == 4:
        return y, x
    elif opcion == 5:
        return y, -x
    elif opcion == 6:
        return -y, x
    else:
        return -y, -x


conexiones = {}
with open('input.txt', 'r', encoding='utf-8') as archivo:
    for linea in archivo:
        linea = linea.strip()
        if not linea:
            continue

        origen, destinos = linea.split('-')
        origen = int(origen)
        conexiones.setdefault(origen, set())

        for destino in destinos.split(','):
            vecino = int(destino)
            conexiones.setdefault(vecino, set())
            conexiones[origen].add(vecino)
            conexiones[vecino].add(origen)

# Parte 1: eliminar capas exteriores hasta llegar al centro.
luces = set(conexiones)
while len(luces) > 1:
    interiores = set()
    for luz in luces:
        if len(conexiones[luz] & luces) == 4:
            interiores.add(luz)
    luces = interiores
    if not luces:
        raise ValueError('No se ha encontrado un centro unico.')

print('Parte 1:', next(iter(luces)))

# Parte 2: reconstruir posiciones mediante distancias a dos esquinas.
numero_luces = len(conexiones)
lado = 1
while lado * lado < numero_luces:
    lado += 1
if lado * lado != numero_luces:
    raise ValueError('La cantidad de luces no forma un cuadrado.')

esquinas = [luz for luz in conexiones if len(conexiones[luz]) == 2]
if len(esquinas) != 4:
    raise ValueError('Deben existir exactamente cuatro esquinas.')

esquina_a = esquinas[0]
desde_a = distancias(esquina_a, conexiones)
esquinas_vecinas = [e for e in esquinas if desde_a[e] == lado - 1]
if len(esquinas_vecinas) != 2:
    raise ValueError('No se encuentran las esquinas adyacentes.')

esquina_b = esquinas_vecinas[0]
desde_b = distancias(esquina_b, conexiones)

posiciones = {}
for luz in conexiones:
    x = (desde_a[luz] - desde_b[luz] + lado - 1) // 2
    y = desde_a[luz] - x
    posiciones[luz] = (x, y)

referencias = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
if not all(luz in posiciones for luz in [1, 2, 3, 2026]):
    raise ValueError('Faltan las luces de referencia o la luz 2026.')

for opcion in range(8):
    x1, y1 = orientar(*posiciones[1], opcion)
    dx = 47 - x1
    dy = 30 - y1

    coincide = True
    for luz, (x_esperado, y_esperado) in referencias.items():
        x, y = orientar(*posiciones[luz], opcion)
        if (x + dx, y + dy) != (x_esperado, y_esperado):
            coincide = False
            break

    if coincide:
        x, y = orientar(*posiciones[2026], opcion)
        print('Parte 2:', (x + dx, y + dy))
        break
else:
    raise ValueError('Ninguna orientacion coincide con las referencias.')
