graph = {
    'A': [('T1', 0)],
    'T1': [('T2', 5), ('T3', 2), ('T4', 3)],
    'T2': [('T7', 8), ('T5', 7)],
    'T3': [('T8', 13), ('T9', 11)],
    'T4': [('T9', 10), ('T6', 2)],
    'T5': [('T8', 3)],
    'T6': [('T10', 9)],
    'T7': [('T11', 1)],
    'T8': [('T11', 6), ('T12', 2)],
    'T9': [('T12', 1)],
    'T10': [('T12', 6)],
    'T11': [('T13', 4)],
    'T12': [('T13', 3)],
    'T13': [('B', 0)],
    'B': []
}
distance = {node: float('inf') for node in graph}
parent = {node: None for node in graph}
distance['A'] = 0
unvisited = list(graph.keys())
visited = []
while unvisited:
    current = None
    min_distance = float('inf')
    for node in unvisited:
        if distance[node] < min_distance:
            min_distance = distance[node]
            current = node
    if current is None:
        break
    unvisited.remove(current)
    visited.append(current)
    if current == 'B':
        break
    for neighbor, weight in graph[current]:
        new_distance = distance[current] + weight
        if new_distance < distance[neighbor]:
            distance[neighbor] = new_distance
            parent[neighbor] = current
path = []
node = 'B'
if distance['B'] != float('inf'):
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    print("Ամենակարճ ճանապարհը՝", " -> ".join(path))
    print("Ընդհանուր կշիռը՝", distance['B'])
else:
    print("A-ից B ճանապարհ գոյություն չունի։")
print("Մշակված գագաթները՝", visited)
