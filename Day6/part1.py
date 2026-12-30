def diagonal(esquina, luces):
    # Hacer bfs hasta que la cola sea de la longitud del lado (máxima)
    cola_old = set()
    cola_new = {esquina}

    ya_visitados = {esquina}

    while len(cola_old) < len(cola_new):
        cola_old = cola_new.copy()
        cola_new = set()
        for luz in cola_old:
            for direccion in luces[luz]:
                if direccion not in ya_visitados:
                    cola_new.add(direccion)
                    ya_visitados.add(direccion)
    return cola_old


ruta = r"/home/alonso/Programacion/advent-of-code-2026/Day6/input.txt"
with open(ruta) as input:
    # Datos
    lights = [line.strip().split("-") for line in input]
    lights = [
        [int(light[0]), [int(l) for l in light[1].split(",")]] for light in lights
    ]
    lights = {l[0]: set(l[1]) for l in lights}
    light_keys = list(lights.keys())
    for light in light_keys:
        for connection in lights[light]:
            if connection in lights:
                lights[connection].add(light)
            else:
                lights[connection] = {light}
    lights = {
        light: connection
        for light, connection in sorted(lights.items(), key=lambda item: item[0])
    }

    # Esquinas
    esquinas = []
    perimetro = 0
    for light in lights:
        if len(lights[light]) == 2:
            esquinas.append(light)

    diagonales = [diagonal(esquina, lights) for esquina in esquinas]

    centro = diagonales[0].intersection(diagonales[1], diagonales[2], diagonales[3])

    print(centro)
