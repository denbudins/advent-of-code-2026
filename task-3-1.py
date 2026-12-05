from itertools import combinations

with open("task-3.txt", "r") as file:
    points = {
        (x, y)
        for y, line in enumerate(file)
        for x, char in enumerate(line)
        if char == "#"
    }

squares = set()

for a, b in combinations(points, 2):
    ax, ay = a
    bx, by = b

    dx = bx - ax
    dy = by - ay

    for rx, ry in [(-dy, dx), (dy, -dx)]:
        c = (bx + rx, by + ry)
        d = (ax + rx, ay + ry)

        if c in points and d in points:
            squares.add(frozenset((a, b, c, d)))

print(len(squares))