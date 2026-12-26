def buscar_cuadrados(i, j, mapa):
    cuadrados = 0
    for i2 in range(j + 1, len(mapa[i])):
        # print(i, j, ",", i, i2, ",", i + i2 - j, j, ",", i + i2 - j, i2)
        if (
            i + i2 - j < len(mapa)
            and mapa[i][i2] == "#"
            and mapa[i + i2 - j][j] == "#"
            and mapa[i + i2 - j][i2] == "#"
        ):
            cuadrados += 1
    return cuadrados


ruta = r"/home/alonso/Programacion/advent-of-code-2026/Day3/input.txt"
with open(ruta) as input:
    mapa = [list(line.strip()) for line in input]
    cuadrados = 0
    for i in range(len(mapa)):
        for j in range(len(mapa)):
            if mapa[i][j] == "#":
                cuadrados += buscar_cuadrados(i, j, mapa)
    print(cuadrados)
