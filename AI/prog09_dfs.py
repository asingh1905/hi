graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

def dfs(start):
    visited = []
    stack = []

    visited.append(start)
    stack.append(start)

    while stack:
        vertex = stack.pop()
        print(vertex, end=" ")

        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.append(neighbour)
                stack.append(neighbour)

print("DFS Traversal:")
dfs('A')
print()
