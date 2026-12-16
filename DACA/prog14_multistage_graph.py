INF = float('inf')

def multistage_graph(graph, n):
    cost = [0] * n
    path = [0] * n

    for i in range(n - 2, -1, -1):
        min_cost = INF
        for j in range(i + 1, n):
            if graph[i][j] != INF and graph[i][j] + cost[j] < min_cost:
                min_cost = graph[i][j] + cost[j]
                path[i] = j
        cost[i] = min_cost

    route = [0]
    curr = 0
    while curr != n - 1:
        curr = path[curr]
        route.append(curr)

    return cost[0], route

n = 8
graph = [[INF] * n for _ in range(n)]
edges = [
    (0, 1, 1), (0, 2, 2), (0, 3, 5),
    (1, 4, 4), (1, 5, 11), (2, 4, 9), (2, 5, 5), (2, 6, 16), (3, 6, 2),
    (4, 7, 18), (5, 7, 13), (6, 7, 2)
]
for u, v, w in edges:
    graph[u][v] = w

min_cost, route = multistage_graph(graph, n)
print(f"Minimum Cost from Source (0) to Sink ({n - 1}): {min_cost}")
print("Shortest Path:", " -> ".join(map(str, route)))
