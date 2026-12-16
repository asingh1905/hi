def warshall(graph, V):
    reach = [row[:] for row in graph]
    for k in range(V):
        for i in range(V):
            for j in range(V):
                reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
    return reach

V = 4
graph = [
    [1, 1, 0, 1],
    [0, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
]

closure = warshall(graph, V)
print("Transitive Closure Matrix:")
for row in closure:
    print(" ".join(map(str, row)))
