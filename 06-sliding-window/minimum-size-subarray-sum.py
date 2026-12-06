
target = int(input())
n = int(input())
arr = list(map(int, input().split()))

left = 0
window_sum = 0
min_length = n + 1

for right in range(n):
    window_sum += arr[right]

    while window_sum >= target:
        current_length = right - left + 1

        if current_length < min_length:
            min_length = current_length

        window_sum -= arr[left]
        left += 1

if min_length == n + 1:
    print(0)
else:
    print(min_length)
