with open("./input.txt") as file:
    ids = file.readlines()
    frecuencias = {id: 0 for id in ids}
    for id in ids:
        frecuencias[id]+=1
    frecuencias_sorted = sorted(frecuencias.items(), key=lambda item: item[1])
    frecuencias_sorted.reverse()
    sol = 1;
    for item in frecuencias_sorted[0:3]:
        sol *= int(item[0].strip())

    print(sol)