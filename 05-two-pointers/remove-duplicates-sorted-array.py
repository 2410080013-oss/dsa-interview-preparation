n = int(input())
arr = list(map(int, input().split()))

if n == 0:
    print(0)
else:
    left = 0

    for right in range(1, n):
        if arr[right] != arr[left]:
            left += 1
            arr[left] = arr[right]

    print(*arr[:left + 1])
