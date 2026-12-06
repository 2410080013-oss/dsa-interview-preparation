
parent = [0, 1, 1, 2, 3, 4]

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])

    return parent[x]


print("Before Find:", parent)

print("Representative of 5:", find(5))

print("After Find:", parent)
