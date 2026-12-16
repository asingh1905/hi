INF = float('inf')

def floyd_warshall(graph, V):
    dist = [row[:] for row in graph]

    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    print("All-Pairs Shortest Distance Matrix:")
    for i in range(V):
        row = [f"{dist[i][j]:>4}" if dist[i][j] != INF else " INF" for j in range(V)]
        print(" ".join(row))

V = 4
graph = [
    [0,   3,   INF, 7],
    [8,   0,   2,   INF],
    [5,   INF, 0,   1],
    [2,   INF, INF, 0]
]
floyd_warshall(graph, V)
