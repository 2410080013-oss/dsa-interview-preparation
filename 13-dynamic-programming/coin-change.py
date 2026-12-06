
n = int(input("Enter number of coins: "))
coins = list(map(int, input().split()))

amount = int(input("Enter target amount: "))

dp = [float('inf')] * (amount + 1)
dp[0] = 0

for i in range(1, amount + 1):
    for coin in coins:
        if coin <= i:
            dp[i] = min(dp[i], dp[i - coin] + 1)

if dp[amount] == float('inf'):
    print("Change not possible")
else:
    print("Minimum Coins:", dp[amount])
