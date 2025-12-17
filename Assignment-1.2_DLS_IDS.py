# Implement DLS and IDS algorithms on a graph in Python.

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Depth-Limited Search (DLS)
def dls(graph, node, target, limit, visited=None):
    if visited is None:
        visited = set()
    
    if limit == 0:
        return False
    
    visited.add(node)
    
    if node == target:
        return True
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            if dls(graph, neighbor, target, limit - 1, visited):
                return True
    
    return False

# Iterative Deepening Search (IDS)
def ids(graph, start, target):
    depth = 0
    while True:
        visited = set()
        if dls(graph, start, target, depth, visited):
            print(f"Target {target} found at depth {depth}")
            return True
        depth += 1
print("IDS Traversal:")
ids(graph, 'A', 'F')
# Example usage of DLS
print("\nDLS Traversal:")
if dls(graph, 'A', 'F', 3):
    print("Target F found within depth limit")
else:
    print("Target F not found within depth limit")
    