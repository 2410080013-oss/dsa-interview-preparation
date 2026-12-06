
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = {i: [] for i in range(n)}

for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

visited = set()

def dfs(vertex):
    visited.add(vertex)

    for neighbour in graph[vertex]:
        if neighbour not in visited:
            dfs(neighbour)

count = 0

for vertex in range(n):
    if vertex not in visited:
        dfs(vertex)
        count += 1

print("Connected Components:", count)
