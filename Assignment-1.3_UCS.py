import heapq

graph_cost = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('F', 1)],
    'D': [],
    'E': [],
    'F': []
}

def uniform_cost_search(graph, start, goal):
    pq = [(0, start)]
    visited = set()

    while pq:
        cost, node = heapq.heappop(pq)

        if node == goal:
            print(f"Goal reached with cost {cost}")
            return

        if node not in visited:
            visited.add(node)
            for neighbour, weight in graph[node]:
                heapq.heappush(pq, (cost + weight, neighbour))

print("Uniform Cost Search:")
uniform_cost_search(graph_cost, 'A', 'F')
