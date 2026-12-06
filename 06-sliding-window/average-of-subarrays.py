
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

window_sum = sum(arr[:k])

print(window_sum / k, end=" ")

for i in range(k, n):
    window_sum = window_sum + arr[i] - arr[i - k]
    print(window_sum / k, end=" ")
