
n = int(input("Enter number of cities: "))

matrix = []

for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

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


for i in range(n):
    for j in range(i + 1, n):
        if matrix[i][j] == 1:
            union(i, j)

provinces = 0

for i in range(n):
    if find(i) == i:
        provinces += 1

print("Number of Provinces:", provinces)
