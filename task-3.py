with open("task-3.txt", "r") as inputFile:
    grid = inputFile.read().splitlines()

rows = len(grid)
cols = len(grid[0])

squares = []

for row in range(rows):
    for col in range(cols):
        if grid[row][col] != "#":
            continue

        for col2 in range(col + 1, cols):
            if grid[row][col2] != "#":
                continue

            size = col2 - col
            bottom_row = row + size

            if bottom_row >= rows:
                break

            if (grid[bottom_row][col] == "#" and
                grid[bottom_row][col2] == "#"):

                squares.append([
                    (row, col),
                    (row, col2),
                    (bottom_row, col),
                    (bottom_row, col2)
                ])

print(len(squares))