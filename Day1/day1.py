data = []


def ReadData(path):
    with open(path, "r") as file:
        for item in file:
            data.append(item.strip())

# Part 1
def Part1(path):
    ReadData(path)
    most_common = dict()
    for i in data:
        if most_common.get(i) != None:
            most_common[i] = int(most_common.get(i)) + 1
        else:
            most_common[i] = 1

    most_common = dict(sorted(most_common.items(),reverse=True, key=lambda item: item[1]))
    top3 = list(most_common.keys())[:3]
    result = 1
    for i in top3:
        result *= int(i)
    print(result)

# Part 2
def Part2(path):
    ReadData(path)
    least_common = dict()
    for i in data:
        if least_common.get(i) != None:
            least_common[i] = int(least_common.get(i)) + 1
        else:
            least_common[i] = 1

    least_common = dict(sorted(least_common.items(),key=lambda item: item[1]))
    top3 = list(least_common.keys())[:3]
    result = 1
    for i in top3:
        result *= int(i)
    print(result)

#Part1("input.txt")
Part2("input.txt")
