
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

for i in range(e):
    u, v, weight = map(int, input().split())
    edges.append((u, v, weight))

start = int(input("Enter starting vertex: "))

distance = [float('inf')] * n
distance[start] = 0

for i in range(n - 1):
    updated = False

    for u, v, weight in edges:
        if distance[u] != float('inf'):
            if distance[u] + weight < distance[v]:
                distance[v] = distance[u] + weight
                updated = True

    if not updated:
        break

negative_cycle = False

for u, v, weight in edges:
    if distance[u] != float('inf'):
        if distance[u] + weight < distance[v]:
            negative_cycle = True
            break

if negative_cycle:
    print("Negative Weight Cycle Found")
else:
    print("Shortest Distances:")
    for vertex in range(n):
        print(vertex, ":", distance[vertex])
