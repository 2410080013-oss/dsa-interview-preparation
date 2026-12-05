n = int(input())
arr = list(map(int, input().split()))

position = 0

for i in range(n):
    if arr[i] != 0:
        arr[position] = arr[i]
        position = position + 1

while position < n:
    arr[position] = 0
    position = position + 1

print(*arr)
