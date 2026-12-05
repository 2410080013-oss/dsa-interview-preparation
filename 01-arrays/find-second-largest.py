n = int(input())
arr = list(map(int, input().split()))

largest = arr[0]
second = None

for num in arr:
    if num > largest:
        second = largest
        largest = num

    elif num != largest:
        if second == None or num > second:
            second = num

print(second)
