n = int(input())
arr = list(map(int, input().split()))

total = n * (n + 1) // 2
array_sum = sum(arr)

missing = total - array_sum

print(missing)
