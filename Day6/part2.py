import copy


def flip(luces):
    return list(reversed(luces))


def rotar(luces):
    new = copy.deepcopy(luces)
    n = len(luces) - 1
    for j in range(len(luces)):
        for i in range(len(luces)):
            new[i][j] = luces[j][n - i]

    return new


def imprimir(luces):
    for row in range(len(luces)):
        print(luces[row])
    print()


def combinar(luces, r, f):
    if f == 1:
        luces = flip(luces)
    for _ in range(r):
        luces = rotar(luces)

    return luces


def buscar(luces, objetivo):
    for i in range(len(luces)):
        for j in range(len(luces)):
            if luces[i][j] == objetivo:
                return [i, j]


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
        if len(lights[light]) == 3:
            perimetro += 1

    lado = perimetro // 4 + 2

    coordenadas = [[-1 for _ in range(lado)] for _ in range(lado)]
    origen = esquinas[0]
    derecha, abajo = lights[origen]
    comun = lights[derecha].intersection(lights[abajo]).difference({origen}).pop()

    for i in range(lado - 1):
        coordenadas[i][0] = origen
        coordenadas[i + 1][0] = abajo
        coordenadas[i][1] = derecha
        coordenadas[i + 1][1] = comun
        for j in range(lado - 2):
            origen = derecha
            abajo = comun
            derecha = (
                lights[origen]
                .difference({abajo, coordenadas[i][j], coordenadas[i - 1][j + 1]})
                .pop()
            )
            comun = (
                lights[derecha].intersection(lights[abajo]).difference({origen}).pop()
            )
            coordenadas[i][j + 1] = origen
            coordenadas[i + 1][j + 1] = abajo
            coordenadas[i][j + 2] = derecha
            coordenadas[i + 1][j + 2] = comun

        origen = coordenadas[i + 1][0]
        derecha = coordenadas[i + 1][1]
        if i + 1 < lado - 1:
            abajo = lights[origen].difference({coordenadas[i][0], derecha}).pop()
            comun = (
                lights[derecha].intersection(lights[abajo]).difference({origen}).pop()
            )

    ref_1 = [47, 30]
    ref_2 = [29, 59]
    ref_3 = [56, 35]

    for f in range(2):
        for r in range(4):
            estado = combinar(coordenadas.copy(), r, f)
            estado_1 = buscar(estado, 1)
            estado_2 = buscar(estado, 2)
            estado_3 = buscar(estado, 3)
            if (
                estado_1[0] - ref_1[0] == estado_2[0] - ref_2[0]
                and estado_1[1] - ref_1[1] == estado_2[1] - ref_2[1]
            ):
                estado_2026 = buscar(estado, 2026)
                ref_2026 = [
                    estado_2026[0] + (ref_1[0] - estado_1[0]),
                    estado_2026[1] + (ref_1[1] - estado_1[1]),
                ]
                print(ref_2026)


# Tomar una esquina que será 0,0
# Uno de ellos va hacia la derecha y será 0,1
# el otro hacia abajo y será 1,0
# El que sea común a los dos es el 1,1
