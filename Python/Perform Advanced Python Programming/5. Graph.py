# 1.3 Graph using an adjacency list
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B"],
}

for node, neighbors in graph.items():
    print(node, "->", neighbors)
