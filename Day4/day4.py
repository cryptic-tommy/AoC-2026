import re

DEBUG = True

def ReadData(path, data):
    with open(path, "r") as file:
        for item in file:
            data.append(item.strip())

def Part1(path):
    data = []
    ReadData(path, data)
    res = 0
    for line in data:
        res += FindBarcode(line)

    print(f"Total: {res}")

def FindBarcode(line):
    print(line)
    instruction = []
    for idx,v in enumerate(line):
        instruction.append(v)
    for size in range(1, len(line) + 1):
        valid = False
        known = [x for x in range(0, len(instruction), size)]
        print(known)
        if valid:
            return size
    return 0


Part1("example_input.txt")
