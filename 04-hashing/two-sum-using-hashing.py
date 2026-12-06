n = int(input())
arr = list(map(int, input().split()))
target = int(input())

seen = {}

for i in range(n):
    required = target - arr[i]

    if required in seen:
        print(seen[required], i)
        break

    seen[arr[i]] = i
else:
    print("No Solution")
