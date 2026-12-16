import heapq

def astar(graph, h, start, goal):
    q = [(h[start], 0, start, [start])]
    visited = set()

    while q:
        f, g, node, path = heapq.heappop(q)
        if node in visited:
            continue
        visited.add(node)

        if node == goal:
            return path, g

        for n, cost in graph[node]:
            if n not in visited:
                heapq.heappush(q, (g + cost + h[n], g + cost, n, path + [n]))

    return None, float('inf')

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}

h = {'A': 3, 'B': 2, 'C': 1, 'D': 0}

path, cost = astar(graph, h, 'A', 'D')
print("Path:", path)
print("Cost:", cost)
