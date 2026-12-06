n = int(input())
arr = list(map(int, input().split()))

target = int(input())

found = False

for i in range(n):
    if arr[i] == target:
        print("Found at index", i)
        found = True
        break

if not found:
    print("Not Found")
