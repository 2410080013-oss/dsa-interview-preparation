n = int(input())
arr = list(map(int, input().split()))
k = int(input())

frequency = {0: 1}
current_sum = 0
count = 0

for num in arr:
    current_sum += num

    required = current_sum - k

    if required in frequency:
        count += frequency[required]

    frequency[current_sum] = frequency.get(current_sum, 0) + 1

print(count)
