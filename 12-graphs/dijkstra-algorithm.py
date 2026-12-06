
import heapq

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = {i: [] for i in range(n)}

for i in range(e):
    u, v, weight = map(int, input().split())
    graph[u].append((v, weight))
    graph[v].append((u, weight))

start = int(input("Enter starting vertex: "))

distance = [float('inf')] * n
distance[start] = 0

pq = [(0, start)]

while pq:
    current_distance, vertex = heapq.heappop(pq)

    if current_distance > distance[vertex]:
        continue

    for neighbour, weight in graph[vertex]:
        new_distance = current_distance + weight

        if new_distance < distance[neighbour]:
            distance[neighbour] = new_distance
            heapq.heappush(pq, (new_distance, neighbour))

print("Shortest Distances:")

for vertex in range(n):
    print(vertex, ":", distance[vertex])
