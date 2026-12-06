
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = {}

for i in range(n):
    graph[i] = []

print("Enter edges:")

for i in range(e):
    u, v = map(int, input().split())

    graph[u].append(v)
    graph[v].append(u)

print("Adjacency List:")

for vertex in graph:
    print(vertex, "->", graph[vertex])
