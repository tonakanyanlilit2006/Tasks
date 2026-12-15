def BF(n, edges, start):
    names = ['A', 'B', 'C', 'D', 'E',
             'F', 'G', 'H', 'I', 'J']
    dist = [float('inf')] * n
    dist[start] = 0
    for i in range(n - 1):
        changed = False
        for frm, to, cost in edges:
            if dist[frm] != float('inf') and dist[frm] + cost < dist[to]:
                dist[to] = dist[frm] + cost
                changed = True
        print(f"Step {i + 1}:",
              {names[j]: dist[j] for j in range(n)})
        if not changed:
            break

    for frm, to, cost in edges:
        if dist[frm] != float('inf') and dist[frm] + cost < dist[to]:
            print("Negative cycle detected!")
            return
    print("Shortest distances:", 
          {names[j]: dist[j] for j in range(n)})

edges = [
    (8, 9, 2),
    (7, 8, 1),
    (6, 7, -2),
    (6, 8, 3),
    (5, 7, 2),
    (4, 6, 5),
    (4, 5, 3),
    (3, 5, 2),
    (3, 4, -1),
    (2, 4, 4),
    (2, 3, 3),
    (1, 3, 6),
    (1, 2, -2),
    (0, 2, 5),
    (0, 1, 4),
    (1, 6, 8),
    (2, 5, 6)
]
BF(10, edges, 0)
