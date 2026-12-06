n = int(input())
arr = list(map(int, input().split()))

seen = set()

duplicate = False

for num in arr:
    if num in seen:
        duplicate = True
        break
    else:
        seen.add(num)

if duplicate:
    print("Duplicate Found")
else:
    print("No Duplicates")
