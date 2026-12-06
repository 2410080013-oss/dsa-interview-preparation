
n = int(input())
arr = list(map(int, input().split()))

if n < 2:
    print("Second largest does not exist")
else:
    largest = arr[0]
    second = None

    for num in arr:
        if num > largest:
            second = largest
            largest = num

        elif num != largest:
            if second is None or num > second:
                second = num

    if second is None:
        print("Second largest does not exist")
    else:
        print(second)
