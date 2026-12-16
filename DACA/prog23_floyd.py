INF = float('inf')

def floyd(graph, V):
    dist = [row[:] for row in graph]
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

V = 4
graph = [
    [0,   5,   INF, 10],
    [INF, 0,   3,   INF],
    [INF, INF, 0,   1],
    [INF, INF, INF, 0]
]

result = floyd(graph, V)
print("All-Pairs Shortest Distance Matrix:")
for row in result:
    print(" ".join(f"{x:>4}" if x != INF else " INF" for x in row))
