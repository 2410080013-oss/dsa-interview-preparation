
n, edges_count = map(int, input("Enter nodes and edges: ").split())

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
        return

    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a

    parent[root_b] = root_a
    size[root_a] += size[root_b]


for _ in range(edges_count):
    u, v = map(int, input().split())
    union(u, v)

components = 0

for i in range(n):
    if find(i) == i:
        components += 1

print("Connected Components:", components)
