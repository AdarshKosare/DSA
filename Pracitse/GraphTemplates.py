# BFS

from collections import deque

def bfs_graph(start, graph):
    visited = set()
    q = deque([start])
    visited.add(start)


    while q:
        node = q.popleft()
        print(node) # process node

        for neigh in graph[node]:
            if neigh not in visited:
                visited.add(neigh)
                q.append(neigh)




# grid bFS template

def bfs_grid(grid, sr , sc):
    rows, cols = len(grid),len(grid[0])

    q = deque([(sr,sc)]) 
    visited = set([(sr,sc)])

    dirs = [(1,0),(-1,0),(0,1),(0,-1)]

    while q:
        r, c = q.popleft()

        print(r,c) # process cell

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc

            if 0<=nr< rows and 0 <= nc <cols and (nr, nc) not in visited:
                visited.add((nr,nc))
                q.append((nr,nc))

graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1]
}

# bfs_graph(0, graph)

grid = [
    [1, 1, 0],
    [0, 1, 0],
    [0, 0, 1]
]

print()
bfs_grid(grid,0,0)
