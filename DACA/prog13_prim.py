import sys

def prim(graph, n):
    key = [sys.maxsize] * n
    parent = [-1] * n
    visited = [False] * n
    key[0] = 0

    for _ in range(n):
        u = min((v for v in range(n) if not visited[v]), key=lambda v: key[v])
        visited[u] = True

        for v in range(n):
            if graph[u][v] > 0 and not visited[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u

    print("Edges in Minimum Spanning Tree:")
    total_cost = 0
    for i in range(1, n):
        print(f"Edge ({parent[i]} - {i}) with weight {graph[parent[i]][i]}")
        total_cost += graph[parent[i]][i]
    print(f"Total Minimum Cost = {total_cost}")

graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 0, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]
prim(graph, 5)
