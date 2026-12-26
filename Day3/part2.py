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


def buscar_rombos(i, j, mapa):
    cuadrados = 0
    for i2 in range(i, len(mapa)):
        for j2 in range(j + 1, len(mapa)):
            deltai = i2 - i
            deltaj = j2 - j
            if (
                (i + deltai + deltaj < len(mapa))
                and (j + deltaj < len(mapa))
                and (j - deltai >= 0)
            ):
                square2 = [i + deltai, j + deltaj]
                square3 = [square2[0] + deltaj, square2[1] - deltai]
                square4 = [square3[0] - deltai, square3[1] - deltaj]
                if (
                    mapa[square2[0]][square2[1]] == "#"
                    and mapa[square3[0]][square3[1]] == "#"
                    and mapa[square4[0]][square4[1]] == "#"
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
                cuadrados += buscar_rombos(i, j, mapa)
    print(cuadrados)
