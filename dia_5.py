with open("input.txt", "r") as archivo:
    botones = [boton.strip("[]") for boton in archivo.read().split()]
    

def pulsar(numero, boton):
    if boton == 'oct':
        return int(oct(numero)[2:])
    elif boton == 'bksp':
        return numero // 10
    elif '->' in boton:
        origen, destino = boton.split('->')
        return int(str(numero).replace(origen, destino))
    elif boton.startswith('*'):
        return numero * int(boton[1:])
    elif boton.startswith('/'):
        return numero // int(boton[1:])
    else:
        return int(str(numero) + boton) if numero != 0 else int(boton)


# Parte 1: cero, una, dos o tres pulsaciones.
resultados = {0}
actuales = {0}

for _ in range(3):
    siguientes = set()
    for numero in actuales:
        for boton in botones:
            siguientes.add(pulsar(numero, boton))
    resultados.update(siguientes)
    actuales = siguientes

print('Parte 1:', sum(resultados))

# Parte 2: tantas pulsaciones como haga falta, sin superar 9999.
resultados = {0}
actuales = {0}

while actuales:
    siguientes = set()
    for numero in actuales:
        for boton in botones:
            nuevo = pulsar(numero, boton)
            if nuevo <= 9999 and nuevo not in resultados:
                siguientes.add(nuevo)
    resultados.update(siguientes)
    actuales = siguientes

print('Parte 2:', sum(resultados))
