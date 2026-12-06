
import heapq

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = {i: [] for i in range(n)}

for i in range(e):
    u, v, weight = map(int, input().split())
    graph[u].append((weight, v))
    graph[v].append((weight, u))

visited = set()
pq = [(0, 0)]
total_weight = 0
edges_used = 0

while pq and edges_used < n:
    weight, vertex = heapq.heappop(pq)

    if vertex in visited:
        continue

    visited.add(vertex)
    total_weight += weight
    edges_used += 1

    for edge_weight, neighbour in graph[vertex]:
        if neighbour not in visited:
            heapq.heappush(pq, (edge_weight, neighbour))

if len(visited) == n:
    print("Minimum Spanning Tree Weight:", total_weight)
else:
    print("Minimum Spanning Tree not possible")
