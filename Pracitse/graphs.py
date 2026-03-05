graph = {
    0: [1, 2],
    1: [0],
    2: [0, 3],
    3: [2]
}

def dfs(node, visited):
    if node in visited:
        return
    
    visited.add(node)

    print(node) # process node

    for neighbor in graph[node]:
        dfs(neighbor, visited)

dfs(0, set())
  