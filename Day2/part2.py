def travel_until(color, data):
    location = data["location"]

    location += distance(color, data)

    data["location"] = location
    return data


def distance(color, data):
    location = data["location"]
    pattern = data["pattern"]

    target = list(pattern).index(color)
    distance = (target - location) % len(pattern)

    return distance if distance != 0 else len(pattern)


def optimal_colors(data):
    pattern = data["pattern"]
    color = pattern[data["location"] % len(pattern)]
    pattern = list(pattern)
    pattern = pattern[pattern.index(color) :] + pattern[: pattern.index(color)]
    pattern.reverse()
    pattern = [pattern[-1]] + pattern[:-1]
    return pattern


ruta = r"/home/alonso/Programacion/advent-of-code-2026/Day2/input.txt"
with open(ruta) as file:
    input = file.readline()
    data = {"location": 0, "pattern": "roygbv"}
    instrucciones = {i: 0 for i in data["pattern"]}
    for i in input:
        instrucciones[i] += 1
    # Repetir tantas veces como instrucciones
    for _ in range(len(input)):
        # Elegir la orden disponible que más distancia recorra
        for i in optimal_colors(data):
            # Avanzar esa distancia y eliminar la instrucción
            if instrucciones[i] > 0:
                data = travel_until(i, data)
                instrucciones[i] -= 1
                break
    print(data)
