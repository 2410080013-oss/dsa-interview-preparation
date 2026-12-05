def binary_search(arr, low, high, target):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif arr[mid] < target:
        return binary_search(arr, mid + 1, high, target)

    else:
        return binary_search(arr, low, mid - 1, target)


n = int(input())
arr = list(map(int, input().split()))
target = int(input())

result = binary_search(arr, 0, n - 1, target)

if result == -1:
    print("Not Found")
else:
    print("Found at index", result)
