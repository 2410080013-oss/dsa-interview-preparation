
n, m = map(int, input("Enter vertices and edges: ").split())

edges = []

for _ in range(m):
    u, v, weight = map(int, input().split())
    edges.append((weight, u, v))

edges.sort()

parent = list(range(n))
size = [1] * n


def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])

    return parent[x]


def union(a, b):
    root_a = find(a)
    root_b = find(b)

    if root_a == root_b:
        return False

    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a

    parent[root_b] = root_a
    size[root_a] += size[root_b]

    return True


total_weight = 0
selected_edges = []

for weight, u, v in edges:

    if union(u, v):
        total_weight += weight
        selected_edges.append((u, v, weight))

print("Selected Edges:")

for edge in selected_edges:
    print(edge)

if len(selected_edges) == n - 1:
    print("Minimum Spanning Tree Weight:", total_weight)
else:
    print("Minimum Spanning Tree does not exist")
