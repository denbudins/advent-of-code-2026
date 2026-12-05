from collections import Counter
from math import prod

with open("task-1.txt", "r") as inputFile:
    numbers = [
        int(line.strip())
        for line in inputFile
        if line.strip()
    ]

mostCommon = Counter(numbers).most_common(3)
leastCommon = Counter(numbers).most_common()[::-1][:3]
total = prod(int(number) for number, _ in mostCommon)
totalLeast = prod(int(number) for number, _ in leastCommon)
print("Task 1 answer:",total)
print("Task 2 answer:", totalLeast)