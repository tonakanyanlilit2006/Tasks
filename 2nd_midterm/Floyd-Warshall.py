INF = float("inf")
nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
edges = [
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('B', 'D', 5),
    ('B', 'E', 3),
    ('C', 'B', -1),
    ('C', 'D', 8),
    ('C', 'F', 7),
    ('D', 'F', 2),
    ('D', 'G', 6),
    ('E', 'D', 1),
    ('E', 'G', 4),
    ('F', 'E', 2),
    ('F', 'G', 3)
]
def FW(nodes, edges):
    n = len(nodes)
    dp = [[INF] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 0
    nxt = [[None] * n for _ in range(n)]
    for frm, to, cost in edges:
        i = nodes.index(frm)
        j = nodes.index(to)
        dp[i][j] = cost
        nxt[i][j] = j
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dp[i][k] + dp[k][j] < dp[i][j]:
                    dp[i][j] = dp[i][k] + dp[k][j]
                    nxt[i][j] = nxt[i][k]
        print(f"Step {k + 1} (via {nodes[k]}):")
        for row in dp:
            print(row)
    for k in range(n):
        if dp[k][k] < 0:
            for i in range(n):
                for j in range(n):
                    if dp[i][k] != INF and dp[k][j] != INF:
                        dp[i][j] = -INF
                        nxt[i][j] = None
    return dp, nxt

distances, next_node = FW(nodes, edges)
print("\nShortest distances:")
for i in range(len(nodes)):
    print(nodes[i], distances[i])