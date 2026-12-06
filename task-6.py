from collections import deque
from collections import defaultdict

def bfs(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances

def find_corners(graph):
    corners = []

    # Tvoj kod
    for node, neighbors in graph.items():
        if len(neighbors) == 2:
            corners.append(node)

    return corners

graph = defaultdict(set)

with open("task-6.txt", "r") as inputFile:
    for line in inputFile:
        node, neighbors = line.strip().split("-")

        node = int(node)
        neighbors = list(map(int, neighbors.split(",")))

        for neighbor in neighbors:
            graph[node].add(neighbor)
            graph[neighbor].add(node)

corners = find_corners(graph)

all_distances = {}

for corner in corners:
    distances = bfs(graph, corner)
    all_distances[corner] = distances

for node in graph:
    node_distances = []

    for corner in corners:
        distance = all_distances[corner][node]
        node_distances.append(distance)

    if len(set(node_distances)) == 1:
        print(node)
        break