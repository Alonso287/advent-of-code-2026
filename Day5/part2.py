def operate(n, order):
    match order:
        case 0:
            return n
        case 1:
            return int(str(n).replace("1", "9"))
        case 2:
            return int(str(n).replace("0", "7"))
        case 3:
            if n < 10:
                return 0
            return int(str(n)[:-1])
        case 4:
            return n * 6
        case 5:
            return n * 9
        case 6:
            return n * 10 + 9
        case 7:
            return n * 10 + 2
        case 8:
            return int(oct(n)[2:])
        case 9:
            return int(n / 3)


def try_all(combinaciones):
    comb_old = combinaciones.copy()
    comb_new = combinaciones.copy()
    for i in range(10):
        for comb in comb_old:
            n = operate(comb, i)
            if n < 10000:
                comb_new.add(n)
    return comb_old.union(comb_new)


ruta = r"/home/alonso/Programacion/advent-of-code-2026/Day5/input.txt"
with open(ruta) as input:
    instructions = input.readline().split(" ")
    number = 0
    total = {0}

    len_old = len(total)
    len_new = len(total)

    while True:
        len_old = len(total)
        total = try_all(total)
        len_new = len(total)
        if len_old == len_new:
            break
    print(sum(total))
