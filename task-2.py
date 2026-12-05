with open("task-2.txt", "r") as inputFile:
    instructions = inputFile.read().strip()

colors = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

current = 0
total = 0
total2 = 0

for instruction in instructions:
    target = colors[instruction]
    total += (target - current) % 6 or 6
    current = target

print(total)

current = 0
order = sorted(colors, key=lambda c: -colors[c] % 6)
reorderedInstructions = "".join(c * instructions.count(c) for c in order)

for instruction in reorderedInstructions:
    target = colors[instruction]
    total2 += (target - current) % 6 or 6
    current = target

print(total2)