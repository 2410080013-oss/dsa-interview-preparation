
from collections import deque

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = {i: [] for i in range(n)}

for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

start = int(input("Enter starting vertex: "))
end = int(input("Enter destination vertex: "))

distance = [-1] * n
queue = deque([start])
distance[start] = 0

while queue:
    vertex = queue.popleft()

    for neighbour in graph[vertex]:
        if distance[neighbour] == -1:
            distance[neighbour] = distance[vertex] + 1
            queue.append(neighbour)

print("Shortest Distance:", distance[end])
