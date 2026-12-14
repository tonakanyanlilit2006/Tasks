from collections import deque
graph = {
    'A': ['D', 'E'],
    'B': ['E', 'F'],
    'C': ['F', 'G'],
    'D': ['H'],
    'E': ['H', 'I'],
    'F': ['I', 'J'],
    'G': ['J'],
    'H': ['K'],
    'I': ['K', 'L'],
    'J': ['L'],
    'K': ['M'],
    'L': ['M'],
    'M': ['N'],
    'N': []
}
indegree = {node: 0 for node in graph}
for node in graph:
    for neighbor in graph[node]:
        indegree[neighbor] += 1
queue = deque([node for node in graph if indegree[node] == 0])
result = []
step = 1
while queue:
    node = queue.popleft()
    result.append(node)
    print(f"Step {step}: {node}")
    for neighbor in graph[node]:
        indegree[neighbor] -= 1
        if indegree[neighbor] == 0:
            queue.append(neighbor)
    print("Queue:", list(queue))
    step += 1
if len(result) == len(graph):
    print("\nTopological order:", result)
else:
    print("Graph contains a cycle")