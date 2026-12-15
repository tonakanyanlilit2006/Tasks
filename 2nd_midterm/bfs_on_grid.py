from collections import deque
grid = [
    [0, 0, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 0, 0],
    [1, 0, 0, 0]]
start = (0, 0)
end = (3, 3)
directions = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]
queue = deque([start])
visited = []
parent = {start: None}
found = False
rows = len(grid)
cols = len(grid[0])
while queue and not found:
    node = queue.popleft()
    visited.append(node)
    if node == end:
        found = True
        break
    row, col = node

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc
        if 0 <= new_row < rows and 0 <= new_col < cols:
            neighbor = (new_row, new_col)
            if grid[new_row][new_col] == 0 and neighbor not in parent:
                parent[neighbor] = node
                if neighbor == end:
                    found = True
                    break
                queue.append(neighbor)

path = []
if found:
    node = end
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

print("Ուսումնասիրված բջիջները:", visited)
print("Գտնված ճանապարհը:", path)