
n = 6

parent = list(range(n))
rank = [0] * n


def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])

    return parent[x]


def union(a, b):
    root_a = find(a)
    root_b = find(b)

    if root_a == root_b:
        return

    if rank[root_a] < rank[root_b]:
        parent[root_a] = root_b

    elif rank[root_a] > rank[root_b]:
        parent[root_b] = root_a

    else:
        parent[root_b] = root_a
        rank[root_a] += 1


union(0, 1)
union(2, 3)
union(0, 2)
union(4, 5)

print("Parent Array:", parent)
print("Rank Array:", rank)

print("Are 0 and 3 connected?", find(0) == find(3))
print("Are 0 and 5 connected?", find(0) == find(5))
