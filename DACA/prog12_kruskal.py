def find(parent, i):
    if parent[i] == i:
        return i
    parent[i] = find(parent, parent[i])
    return parent[i]

def union(parent, rank, x, y):
    rx, ry = find(parent, x), find(parent, y)
    if rank[rx] < rank[ry]:
        parent[rx] = ry
    elif rank[rx] > rank[ry]:
        parent[ry] = rx
    else:
        parent[ry] = rx
        rank[rx] += 1

def kruskal(n, edges):
    edges.sort()
    parent = list(range(n))
    rank = [0] * n
    mst, total_cost = [], 0

    for w, u, v in edges:
        rx, ry = find(parent, u), find(parent, v)
        if rx != ry:
            union(parent, rank, rx, ry)
            mst.append((u, v, w))
            total_cost += w

    return mst, total_cost

edges = [(10, 0, 1), (6, 0, 2), (5, 0, 3), (15, 1, 3), (4, 2, 3)]
n = 4
mst, cost = kruskal(n, edges)
print("Edges in Minimum Spanning Tree:")
for u, v, w in mst:
    print(f"Edge ({u} - {v}) with weight {w}")
print(f"Total Minimum Cost = {cost}")
