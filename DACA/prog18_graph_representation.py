class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.adj_matrix = [[0] * vertices for _ in range(vertices)]
        self.adj_list = {i: [] for i in range(vertices)}

    def add_edge(self, u, v, directed=False):
        self.adj_matrix[u][v] = 1
        self.adj_list[u].append(v)
        if not directed:
            self.adj_matrix[v][u] = 1
            self.adj_list[v].append(u)

    def display(self):
        print("Adjacency Matrix:")
        for row in self.adj_matrix:
            print(" ".join(map(str, row)))

        print("\nAdjacency List:")
        for u in self.adj_list:
            print(f"Vertex {u} -> {self.adj_list[u]}")

g = Graph(4)
g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 2)
g.add_edge(2, 3)
g.display()
