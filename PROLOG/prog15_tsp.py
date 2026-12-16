from itertools import permutations

def tsp(graph, start=0):
    n = len(graph)
    vertices = [i for i in range(n) if i != start]
    min_cost = float('inf')
    best_path = None

    for perm in permutations(vertices):
        current_cost = 0
        k = start
        for v in perm:
            current_cost += graph[k][v]
            k = v
        current_cost += graph[k][start]
        if current_cost < min_cost:
            min_cost = current_cost
            best_path = [start] + list(perm) + [start]

    return min_cost, best_path

graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

min_cost, best_path = tsp(graph, 0)
print("Minimum Travelling Salesman Cost:", min_cost)
print("Optimal Tour:", " -> ".join(map(str, best_path)))
