
parent = [0, 1, 2, 3, 4, 5]

def find(x):
    if parent[x] == x:
        return x

    return find(parent[x])


def union(a, b):
    root_a = find(a)
    root_b = find(b)

    if root_a != root_b:
        parent[root_b] = root_a


union(1, 2)
union(3, 4)
union(2, 3)

print("Parent Array:", parent)

print("Are 1 and 4 in same group?",
      find(1) == find(4))

print("Are 1 and 5 in same group?",
      find(1) == find(5))
