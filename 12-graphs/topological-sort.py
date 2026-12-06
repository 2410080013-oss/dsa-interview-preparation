
from collections import deque

n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = {i: [] for i in range(n)}
indegree = [0] * n

for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    indegree[v] += 1

queue = deque()

for i in range(n):
    if indegree[i] == 0:
        queue.append(i)

result = []

while queue:
    vertex = queue.popleft()
    result.append(vertex)

    for neighbour in graph[vertex]:
        indegree[neighbour] -= 1

        if indegree[neighbour] == 0:
            queue.append(neighbour)

if len(result) == n:
    print("Topological Order:", *result)
else:
    print("Topological sorting not possible (cycle found)")
