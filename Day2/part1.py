def travel_until(color, data):
    location = data["location"]
    pattern = data["pattern"]

    target = list(pattern).index(color)

    distance = (target - location) % len(pattern)
    location += distance if distance != 0 else len(pattern)

    data["location"] = location
    return data


ruta = r"/home/alonso/Programacion/advent-of-code-2026/Day2/input.txt"
with open(ruta) as file:
    input = file.readline()
    data = {"location": 0, "pattern": "roygbv"}
    for color in input:
        data = travel_until(color, data)
    print(data)
