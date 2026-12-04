DEBUG = True
def ReadData(path, data):
    with open(path, "r") as file:
        for item in file:
            data.append(item.strip())

def Part1(path):
    data = []
    ReadData(path, data)
    if DEBUG:
        for line in data:
            print(line)
    maxSize = len(data[0])
    res = FindSquares(data, maxSize)
    print(f"Squares: {res}")

def FindSquares(grid, maxSize, rotation = False):
    if not rotation:
        print("Find Squares without rotation")
        squares = 0
        lastCoord = maxSize-1
        for r in range(lastCoord):
            for c in range(lastCoord):
                start = [r, c]
                boundry = maxSize - max(r,c)
                for i in range(1, boundry):
                    if i >= boundry: break
                    if CheckSquare(start, grid, i):
                        squares += 1
        return squares
    else:
        print("Find Squares with rotation")
        squares = 0
        lastCoord = maxSize-1
        for r in range(lastCoord):
            for c in range(lastCoord):
                start = [r, c]
                boundry = maxSize - max(r,c)
                for i in range(1, boundry):
                    if i >= boundry: break

                    if CheckSquare(start, grid, i):
                        squares += 1
                    squares += CheckSquareWithRotation(start, grid, i)
        return squares

def CheckSquare(coord, grid, size):
    tl = grid[coord[0]][coord[1]]
    tr = grid[coord[0]][coord[1]+size]
    bl = grid[coord[0]+size][coord[1]]
    br = grid[coord[0]+size][coord[1]+size]
    if tl == "#" and \
        tr == "#" and \
        bl == "#" and \
        br == "#":
            if DEBUG:
                print(f"Coord: {coord}, size: {size}")
                print(f"tl: {coord[0]},{coord[1]} | tr: {coord[0]},{coord[1]+size}")
                print(f"bl: {coord[0]+size},{coord[1]} | br: {coord[0]+size},{coord[1]+size}")
            return True
    return False

def CheckSquareWithRotation(coord, grid, size):
    if size <= 1: return 0
    
    tl = grid[coord[0]][coord[1]]
    if tl != "#": return 0
    res = 0
    for i in range(1, size):
        print(f"Rotation: {i}")
        tr = grid[coord[0]+i][coord[1]+size]
        bl = grid[coord[0]+size-i][coord[1]]
        br = grid[coord[0]+size][coord[1]+size-i]
        if DEBUG:
            print(f"Coord: {coord}, size: {size}")
            print(f"tl: {coord[0]},{coord[1]} | tr: {coord[0]+i},{coord[1]+size}")
            print(f"bl: {coord[0]+size-1},{coord[1]} | br: {coord[0]+size},{coord[1]+size-i}")
        if  tr == "#" and \
            bl == "#" and \
            br == "#":
            res += 1
    return res
# steps per rotation:
#1 : check normally
#for each subsequent do:
#  tl normally
#  tr move down
#  bl move up
#  br move left

def Part2(path):
    data = []
    ReadData(path, data)
    if DEBUG:
        for line in data:
            print(line)
    maxSize = len(data[0])
    res = FindSquares(data, maxSize, True)
    print(f"Squares: {res}")

#Part1("example_input.txt")
Part2("example_input.txt")
