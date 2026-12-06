
coins = list(map(int, input("Enter coin denominations: ").split()))
amount = int(input("Enter target amount: "))

coins.sort(reverse=True)

result = []

for coin in coins:
    while amount >= coin:
        amount -= coin
        result.append(coin)

if amount == 0:
    print("Coins Used:", result)
    print("Minimum Number of Coins:", len(result))
else:
    print("Change not possible using these coins")
