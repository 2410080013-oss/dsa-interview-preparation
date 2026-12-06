
n = int(input())
arr = list(map(int, input().split()))

if n == 0:
    print("Array is empty")
else:
    largest = arr[0]

    for i in arr:
        if i > largest:
            largest = i

    print(largest)
