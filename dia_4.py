def patron_valido(codigo_barras, longitud_patron):
    for posicion_patron in range(longitud_patron):

        color_grupo = None

        for posicion_codigo in range(
            posicion_patron,
            len(codigo_barras),
            longitud_patron
        ):
            color_actual = codigo_barras[posicion_codigo]

            if color_actual == "?":
                continue

            if color_grupo is None:
                color_grupo = color_actual

            elif color_grupo != color_actual:
                return False

    return True

def instrucciones_minimas(codigo_barras):
    for longitud_patron in range(1, len(codigo_barras) + 1):

        if patron_valido(codigo_barras, longitud_patron):
            return longitud_patron

if __name__ == "__main__":

    with open("input.txt", "r") as f:
        total_instrucciones = 0

        for linea in f:
            codigo_barras = linea.strip()
            total_instrucciones += instrucciones_minimas(codigo_barras)

    print("Solución parte uno:", total_instrucciones)

    with open("input.txt", "r") as f:
        codigo_barras = "".join(
            linea.strip()
            for linea in f
        )

    instrucciones_codigo = instrucciones_minimas(codigo_barras)

    print("solución parte dos:", instrucciones_codigo)