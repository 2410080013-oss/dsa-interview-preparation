n = int(input())
arr = list(map(int, input().split()))

target = int(input())

low = 0
high = n - 1

found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == target:
        print("Found at index", mid)
        found = True
        break

    elif arr[mid] < target:
        low = mid + 1

    else:
        high = mid - 1

if not found:
    print("Not Found")
