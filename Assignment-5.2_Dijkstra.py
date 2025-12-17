import sys

def dijkstra(graph, start):
    n = len(graph)
    visited = [False] * n
    distance = [sys.maxsize] * n
    distance[start] = 0

    for _ in range(n):
        # Pick the unvisited vertex with the smallest distance
        min_dist = sys.maxsize
        u = -1
        for i in range(n):
            if not visited[i] and distance[i] < min_dist:
                min_dist = distance[i]
                u = i

        visited[u] = True

        # Update distance for neighbors of u
        for v in range(n):
            if graph[u][v] > 0 and not visited[v]:
                if distance[u] + graph[u][v] < distance[v]:
                    distance[v] = distance[u] + graph[u][v]

    return distance

# Weighted Graph (Adjacency Matrix)
# 0 indicates no direct edge
graph = [
    [0, 4, 0, 0, 0, 0, 0, 8, 0],
    [4, 0, 8, 0, 0, 0, 0, 11, 0],
    [0, 8, 0, 7, 0, 4, 0, 0, 2],
    [0, 0, 7, 0, 9, 14, 0, 0, 0],
    [0, 0, 0, 9, 0, 10, 0, 0, 0],
    [0, 0, 4, 14, 10, 0, 2, 0, 0],
    [0, 0, 0, 0, 0, 2, 0, 1, 6],
    [8, 11, 0, 0, 0, 0, 1, 0, 7],
    [0, 0, 2, 0, 0, 0, 6, 7, 0]
]

start_vertex = 0
shortest_distances = dijkstra(graph, start_vertex)

# Print distances
print(f"Shortest distances from vertex {start_vertex}:")
for i, dist in enumerate(shortest_distances):
    print(f"Vertex {i} : {dist}")
