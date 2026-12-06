
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

for i in range(e):
    u, v, weight = map(int, input().split())
    edges.append((weight, u, v))

edges.sort()

parent = list(range(n))

def find(vertex):
    if parent[vertex] != vertex:
        parent[vertex] = find(parent[vertex])
    return parent[vertex]

def union(u, v):
    root_u = find(u)
    root_v = find(v)

    if root_u != root_v:
        parent[root_v] = root_u
        return True

    return False

total_weight = 0
edges_used = 0

for weight, u, v in edges:
    if union(u, v):
        total_weight += weight
        edges_used += 1

        if edges_used == n - 1:
            break

if edges_used == n - 1:
    print("Minimum Spanning Tree Weight:", total_weight)
else:
    print("Minimum Spanning Tree not possible")
