n = int(input())
prices = list(map(int, input().split()))

minimum = prices[0]
maximum_profit = 0

for i in range(1, n):
    profit = prices[i] - minimum

    if profit > maximum_profit:
        maximum_profit = profit

    if prices[i] < minimum:
        minimum = prices[i]

print(maximum_profit)
