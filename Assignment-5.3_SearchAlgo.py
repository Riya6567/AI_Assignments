from queue import PriorityQueue

# A* Search Algorithm on a grid

def a_star_search(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    
    # Manhattan distance heuristic
    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])
    
    open_set = PriorityQueue()
    open_set.put((0, start))
    
    came_from = {}
    g_score = {start: 0}
    
    while not open_set.empty():
        _, current = open_set.get()
        
        if current == goal:
            # Reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1]
        
        neighbors = [(0,1),(1,0),(0,-1),(-1,0)]  # Right, Down, Left, Up
        for dx, dy in neighbors:
            neighbor = (current[0]+dx, current[1]+dy)
            x, y = neighbor
            if 0 <= x < rows and 0 <= y < cols and grid[x][y] == 0:
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + heuristic(neighbor, goal)
                    open_set.put((f_score, neighbor))
                    came_from[neighbor] = current
                    
    return None  # Path not found

# 0 = free cell, 1 = obstacle
grid = [
    [0,0,0,0,0],
    [1,1,0,1,0],
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,0,0]
]

start = (0,0)
goal = (4,4)

path = a_star_search(grid, start, goal)

print("Shortest path from start to goal:")
print(path)
