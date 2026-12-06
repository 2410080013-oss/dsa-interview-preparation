
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

graph = {i: [] for i in range(n)}

for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

visited = set()

def has_cycle(vertex, parent):
    visited.add(vertex)

    for neighbour in graph[vertex]:
        if neighbour not in visited:
            if has_cycle(neighbour, vertex):
                return True
        elif neighbour != parent:
            return True

    return False

cycle_found = False

for vertex in range(n):
    if vertex not in visited:
        if has_cycle(vertex, -1):
            cycle_found = True
            break

if cycle_found:
    print("Cycle Found")
else:
    print("No Cycle Found")
