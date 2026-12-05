n = int(input())
arr = list(map(int, input().split()))
target = int(input())

found = -1

for i in range(n):
    if arr[i] == target:
        found = i
        break

print(found)
