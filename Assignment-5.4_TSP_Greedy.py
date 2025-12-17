import sys

def tsp_greedy(graph, start=0):
    n = len(graph)
    visited = [False] * n
    path = [start]
    visited[start] = True
    total_cost = 0
    current = start

    for _ in range(n-1):
        min_dist = sys.maxsize
        next_city = None
        for i in range(n):
            if not visited[i] and 0 < graph[current][i] < min_dist:
                min_dist = graph[current][i]
                next_city = i
        path.append(next_city)
        visited[next_city] = True
        total_cost += min_dist
        current = next_city

    # Return to start
    total_cost += graph[current][start]
    path.append(start)
    return path, total_cost

# Distance matrix (symmetric)
graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

path, cost = tsp_greedy(graph, start=0)
print("Greedy TSP Path:", path)
print("Total Cost:", cost)
