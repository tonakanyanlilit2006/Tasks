graph = {
    'A': ['T1'],
    'T1': ['T2', 'T3', 'T4'],
    'T2': ['T7', 'T5'],
    'T3': ['T8', 'T9'],
    'T4': ['T9', 'T6'],
    'T5': ['T8'],
    'T6': ['T10'],
    'T7': ['T11'],
    'T8': ['T11', 'T12'],
    'T9': ['T12'],
    'T10': ['T12'],
    'T11': ['T13'],
    'T12': ['T13'],
    'T13': ['B'],
    'B': []
}
stack = ['A']
visited = []
parent = {'A': None}
found = False
while stack and not found:
    node = stack.pop()
    visited.append(node)
    for neighbor in reversed(graph[node]):
        if neighbor not in parent:
            parent[neighbor] = node
            if neighbor == 'B':
                found = True
                break
            stack.append(neighbor)
path = []
node = 'B'
if found:
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
print("Ուսումնասիրված հանգույցները:", visited)
print("Գտնված ճանապարհը:", " -> ".join(path))