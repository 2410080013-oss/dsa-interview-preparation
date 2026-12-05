n = int(input())
arr = list(map(int, input().split()))

prefix = []
total = 0

for num in arr:
    total = total + num
    prefix.append(total)

print(*prefix)
