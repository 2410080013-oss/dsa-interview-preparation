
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
        return False

    if size[root_a] < size[root_b]:
        root_a, root_b = root_b, root_a

    parent[root_b] = root_a
    size[root_a] += size[root_b]

    return True


cycle_found = False

for _ in range(edges_count):
    u, v = map(int, input().split())

    if not union(u, v):
        cycle_found = True

if cycle_found:
    print("Cycle Detected")
else:
    print("No Cycle Detected")
