def partir_en_partes_iguales(s, n):
    partes = []
    for i in range(int(len(s) / n)):
        partes.append(s[n * i : n * (i + 1)])
    if len(s) % n != 0:
        partes.append(s[-(len(s) % n) :] + ("?" * (n - (len(s) % n))))
    return partes


def test(strings):
    strings = [list(s) for s in strings]
    final = strings.pop()
    for temp in strings:
        for i in range(len(final)):
            if final[i] == "?" and temp[i] != "?":
                final[i] = temp[i]
            if final[i] != temp[i] and temp[i] != "?":
                return False
    return True


def shortest_sequence(code):
    for i in range(1, len(code) + 1):
        if test(partir_en_partes_iguales(code, i)):
            return i

ruta = r"/home/alonso/Programacion/advent-of-code-2026/Day4/input.txt"
with open(ruta) as input:
    barcodes = [line.strip() for line in input]
    sum = 0
    for code in barcodes:
        sum += shortest_sequence(code)
    print(sum)
