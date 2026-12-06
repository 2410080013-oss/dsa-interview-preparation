
n = int(input("Enter number of houses: "))
money = list(map(int, input().split()))

if n == 0:
    print(0)
else:
    dp = [0] * n

    dp[0] = money[0]

    if n > 1:
        dp[1] = max(money[0], money[1])

    for i in range(2, n):
        dp[i] = max(dp[i - 1], money[i] + dp[i - 2])

    print("Maximum Money:", dp[n - 1])
