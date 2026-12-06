
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = []

for i in range(n):
    row = [0] * n
    graph.append(row)

print("Enter edges:")

for i in range(e):
    u, v = map(int, input().split())

    graph[u][v] = 1
    graph[v][u] = 1

print("Adjacency Matrix:")

for row in graph:
    print(*row)
