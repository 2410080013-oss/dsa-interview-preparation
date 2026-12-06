
n = int(input("Enter number of matrices: "))
dimensions = list(map(int, input().split()))

dp = [[0] * n for _ in range(n)]

for length in range(2, n + 1):
    for i in range(n - length + 1):
        j = i + length - 1
        dp[i][j] = float('inf')

        for k in range(i, j):
            cost = (
                dp[i][k]
                + dp[k + 1][j]
                + dimensions[i] * dimensions[k + 1] * dimensions[j + 1]
            )

            dp[i][j] = min(dp[i][j], cost)

print("Minimum Multiplications:", dp[0][n - 1])
