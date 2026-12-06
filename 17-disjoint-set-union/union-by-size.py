
n = 6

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


union(0, 1)
union(2, 3)
union(0, 2)
union(4, 5)

print("Parent Array:", parent)
print("Size Array:", size)

print("Are 0 and 3 connected?", find(0) == find(3))
print("Are 0 and 5 connected?", find(0) == find(5))
