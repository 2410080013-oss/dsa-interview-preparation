
m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))

dp = [[1] * n for _ in range(m)]

for i in range(1, m):
    for j in range(1, n):
        dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

print("Number of Unique Paths:", dp[m - 1][n - 1])
