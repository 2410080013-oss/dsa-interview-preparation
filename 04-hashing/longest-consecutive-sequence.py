n = int(input())
arr = list(map(int, input().split()))

numbers = set(arr)
longest = 0

for num in numbers:

    if num - 1 not in numbers:
        count = 1
        current = num

        while current + 1 in numbers:
            current += 1
            count += 1

        longest = max(longest, count)

print(longest)
