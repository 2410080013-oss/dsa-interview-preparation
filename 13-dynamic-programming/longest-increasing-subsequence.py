
n = int(input("Enter number of elements: "))
arr = list(map(int, input().split()))

if n == 0:
    print("LIS Length: 0")
else:
    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp[i] = max(dp[i], dp[j] + 1)

    print("LIS Length:", max(dp))
