def bpm(bp_graph, u, match_r, seen, num_r):
    for v in range(num_r):
        if bp_graph[u][v] and not seen[v]:
            seen[v] = True
            if match_r[v] < 0 or bpm(bp_graph, match_r[v], match_r, seen, num_r):
                match_r[v] = u
                return True
    return False

def max_bipartite_matching(bp_graph):
    num_l = len(bp_graph)
    num_r = len(bp_graph[0])
    match_r = [-1] * num_r
    result = 0

    for u in range(num_l):
        seen = [False] * num_r
        if bpm(bp_graph, u, match_r, seen, num_r):
            result += 1

    return result, match_r

bp_graph = [
    [0, 1, 1, 0, 0, 0],
    [1, 0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1]
]

max_match, matches = max_bipartite_matching(bp_graph)
print("Maximum Bipartite Matching:", max_match)
for r, l in enumerate(matches):
    if l != -1:
        print(f"Left {l} -> Right {r}")
