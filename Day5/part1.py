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


ruta = r"/home/alonso/Programacion/advent-of-code-2026/Day5/input.txt"
with open(ruta) as input:
    instructions = input.readline().split(" ")
    number = 0
    total = set()
    for i in range(len(instructions) + 1):
        for j in range(len(instructions) + 1):
            for k in range(len(instructions) + 1):
                number = operate(number, i)
                number = operate(number, j)
                number = operate(number, k)
                total.add(number)
                number = 0
    print(sum(total))
