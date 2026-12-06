n = int(input())
arr = list(map(int, input().split()))
target = int(input())

left = 0
right = n - 1

found = False

while left < right:
    total = arr[left] + arr[right]

    if total == target:
        print(arr[left], arr[right])
        found = True
        break

    elif total < target:
        left += 1

    else:
        right -= 1

if not found:
    print("No Pair Found")
