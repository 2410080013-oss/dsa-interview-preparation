
parent = [0, 1, 2, 3, 4, 5]

def find(x):
    if parent[x] == x:
        return x

    return find(parent[x])


print("Parent of 3:", find(3))
print("Parent of 5:", find(5))
