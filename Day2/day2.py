def ReadData(path, data):
    with open(path, "r") as file:
        for item in file:
            data.append(item.strip())

def Part1(path):
    data = []
    ReadData(path, data)
    waypoints = GenerateWaypoints(1050)
    distance = Travel(data[0], waypoints)
    print(distance)

def GenerateWaypoints(repeats):
    pattern = "roygbv"
    waypoints = ""
    for i in range(repeats):
        waypoints += pattern

    return waypoints

def Travel(program, waypoints):
    distance = 0
    idx = 0
    size = len(program)
    steps = 0
    while steps < size:
        for i in range(size):
            #print(f"Look for: {program[steps]}\nWaypoints: {waypoints}")
            nextIdx = waypoints.index(program[steps], 1)
            distance += nextIdx
            waypoints = waypoints[nextIdx:]
            steps += 1
            break

    return distance

# R O Y G B V
def Part2(path):
    data = []
    ReadData(path, data)
    waypoints = GenerateWaypoints(1500)

    newProgram = RearrangeProgram(data[0])

    distance = Travel(newProgram, waypoints)
    print(distance)

def RearrangeProgram(program):
    optimal = ["r", "v", "b", "g", "y", "o"]
    newProgram = ""
    c = {value: 0 for index, value in enumerate(optimal)}
    for i in optimal:
        c[i] = program.count(i)
    for item in c.items():
        newProgram += item[0] * item[1]
    return newProgram

#Part1("input.txt")
Part2("input.txt")
