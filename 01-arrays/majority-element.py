n = int(input())
arr = list(map(int, input().split()))

candidate = None
count = 0

for num in arr:
    if count == 0:
        candidate = num

    if num == candidate:
        count = count + 1
    else:
        count = count - 1

count = 0

for num in arr:
    if num == candidate:
        count = count + 1

if count > n // 2:
    print(candidate)
else:
    print(-1)
